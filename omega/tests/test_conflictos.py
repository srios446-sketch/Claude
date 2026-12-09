import shutil

import pytest
import sinteticos as S

from omega.expediente.modelo import Expediente
from omega.ingesta import consolidar, extraer_carpeta, resolver_conflicto
from omega.ingesta.base import Candidato
from omega.expediente.modelo import Fuente


def cand(campo, valor, archivo):
    return Candidato(campo, valor, Fuente(archivo=archivo, extractor="prueba", confianza=0.9))


def test_mismo_dato_distinto_en_dos_archivos_es_conflicto_y_no_se_aplica(carpeta_proyecto, tmp_path):
    carpeta = tmp_path / "p"
    shutil.copytree(carpeta_proyecto, carpeta)
    S.crear_xlsx(carpeta / "inventario_rev_B_FICTICIO.xlsx", inventario_gasolina=80000)
    res = consolidar(Expediente(), extraer_carpeta(carpeta).candidatos)
    campos = {c.campo for c in res.conflictos_nuevos}
    assert campos == {"sustancias[86290-81-5].inventario_maximo"}
    e = res.expediente
    assert e.sustancia("Gasolina").inventario_maximo is None  # no se eligió por la persona
    c = e.conflictos_pendientes()[0]
    assert len(c.opciones) == 2
    valores = sorted(o.valor["valor"] for o in c.opciones)
    assert valores == [60000.0, 80000.0]
    # resolver = HITL 1
    idx = next(i for i, o in enumerate(c.opciones) if o.valor["valor"] == 60000.0)
    e2 = resolver_conflicto(e, c.id, persona="Revisor Ficticio", opcion=idx)
    assert e2.sustancia("Gasolina").inventario_maximo.a("L") == 60000
    assert e2.conflictos_pendientes() == []
    p = e2.procedencia["sustancias[86290-81-5].inventario_maximo"]
    assert p.confirmado_hitl1 and p.confirmado_por == "Revisor Ficticio"


def test_unidades_distintas_mismo_valor_no_es_conflicto():
    res = consolidar(Expediente(), [cand("ubicacion.superficie_predio", {"valor": 2000, "unidad": "m2"}, "a.pdf"),
                                    cand("ubicacion.superficie_predio", {"valor": 0.2, "unidad": "ha"}, "b.xlsx")])
    assert not res.conflictos_nuevos
    assert len(res.expediente.procedencia["ubicacion.superficie_predio"].fuentes) == 2


def test_nombre_del_proyecto_debe_ser_identico():
    res = consolidar(Expediente(), [cand("proyecto.nombre", "Estación Ficticia Uno", "a.pdf"),
                                    cand("proyecto.nombre", "ESTACION FICTICIA UNO", "b.docx")])
    assert len(res.conflictos_nuevos) == 1
    assert "mayúsculas" in res.conflictos_nuevos[0].motivo


def test_poligono_kml_desplazado_genera_conflicto(carpeta_proyecto, tmp_path):
    carpeta = tmp_path / "p"
    shutil.copytree(carpeta_proyecto, carpeta)
    S.crear_kml(carpeta / "poligono_FICTICIO.kml", desplazar_m=15)
    res = consolidar(Expediente(), extraer_carpeta(carpeta).candidatos)
    assert "ubicacion.poligono_utm" in {c.campo for c in res.conflictos_nuevos}
    assert res.expediente.ubicacion.poligono_utm is None


def test_dato_confirmado_no_se_sobrescribe(expediente_ingestado):
    e = expediente_ingestado
    e.confirmar("proyecto.rfc", "Revisor Ficticio")
    res = consolidar(e, [cand("proyecto.rfc", "XYZ990101AB1", "nuevo.pdf")])
    assert res.expediente.proyecto.rfc == S.RFC
    assert [c.campo for c in res.conflictos_nuevos] == ["proyecto.rfc"]


def test_reingesta_de_lo_mismo_no_duplica_ni_crea_conflictos(carpeta_proyecto, expediente_ingestado):
    res = consolidar(expediente_ingestado, extraer_carpeta(carpeta_proyecto).candidatos)
    assert not res.conflictos_nuevos and not res.aplicados and not res.rechazados
    assert len(res.expediente.procedencia["proyecto.rfc"].fuentes) == 2


def test_conflicto_abierto_acumula_nuevas_opciones():
    e = consolidar(Expediente(), [cand("proyecto.rfc", "AAA010101AB1", "a"), cand("proyecto.rfc", "BBB010101AB1", "b")]).expediente
    e = consolidar(e, [cand("proyecto.rfc", "CCC010101AB1", "c")]).expediente
    assert len(e.conflictos) == 1 and len(e.conflictos[0].opciones) == 3


def test_valor_que_rompe_validacion_se_rechaza():
    res = consolidar(Expediente(), [cand("ubicacion.superficie_predio", {"valor": 1000, "unidad": "m2"}, "a.pdf"),
                                    cand("ubicacion.superficie_obra", {"valor": 1500, "unidad": "m2"}, "a.pdf"),
                                    cand("equipos[TQ-9].sustancia", "Cloro", "b.docx")])
    rech = dict(res.rechazados)
    # se aplica el primero en orden y el segundo se rechaza: nunca quedan ambos
    sup = [m for k, m in rech.items() if k.startswith("ubicacion.superficie")]
    assert len(sup) == 1 and "obra" in sup[0]
    u = res.expediente.ubicacion
    assert (u.superficie_predio is None) != (u.superficie_obra is None)
    assert "no está en el expediente" in rech["equipos[TQ-9].sustancia"]


def test_resolver_con_valor_capturado_y_errores():
    e = consolidar(Expediente(), [cand("ubicacion.municipio", "Uno", "a"), cand("ubicacion.municipio", "Dos", "b")]).expediente
    with pytest.raises(KeyError):
        resolver_conflicto(e, "C999", persona="x", opcion=0)
    e = resolver_conflicto(e, "C001", persona="Revisor Ficticio", valor="Tres")
    assert e.ubicacion.municipio == "Tres" and e.procedencia["ubicacion.municipio"].fuentes[0].extractor == "hitl1"
    with pytest.raises(ValueError, match="ya está resuelto"):
        resolver_conflicto(e, "C001", persona="x", opcion=0)


def test_alias_nombre_a_cas():
    res = consolidar(Expediente(), [cand("sustancias[86290-81-5].nombre", "Gasolina", "a.xlsx"),
                                    cand("sustancias[86290-81-5].cas", "86290-81-5", "a.xlsx"),
                                    cand("sustancias[Gasolina].inventario_maximo", {"valor": 5, "unidad": "m3"}, "b.pdf")])
    assert len(res.expediente.sustancias) == 1
    assert "sustancias[86290-81-5].inventario_maximo" in res.expediente.procedencia


def test_resolver_rechaza_persona_vacia_y_opcion_fuera_de_rango():
    campo = "proyecto.rfc"
    e = consolidar(Expediente(), [cand(campo, "AAA010101AAA", "a.pdf")]).expediente
    e = consolidar(e, [cand(campo, "BBB010101BBB", "b.pdf")]).expediente
    c = e.conflictos_pendientes()[0]
    for kw in ({"persona": " ", "opcion": 0}, {"persona": "x", "opcion": -1}, {"persona": "x", "opcion": len(c.opciones)}):
        with pytest.raises(ValueError):
            resolver_conflicto(e, c.id, **kw)
