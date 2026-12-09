import sinteticos as S

from omega.expediente.modelo import Instrumento
from omega.ingesta import extraer
from omega.ingesta.tablas import interpretar_tabla


def campos(ext):
    return {c.campo: c for c in ext.candidatos}


def test_pdf_texto_y_tablas_con_pagina(carpeta_proyecto):
    ext = extraer(carpeta_proyecto / "memoria_descriptiva_FICTICIA.pdf")
    c = campos(ext)
    assert c["proyecto.rfc"].valor == S.RFC and c["proyecto.rfc"].fuente.pagina == 1
    assert c["proyecto.promovente"].valor == S.PROMOVENTE
    assert c["ubicacion.superficie_predio"].valor == {"valor": 2000.0, "unidad": "m2"}
    pol = c["ubicacion.poligono_utm"]
    assert pol.fuente.pagina == 2 and pol.valor["zona"] == 14 and pol.valor["datum"] == "WGS84"
    assert len(pol.valor["vertices"]) == 5  # 4 vértices + cierre agregado
    inv = c["sustancias[86290-81-5].inventario_maximo"]
    assert inv.valor == {"valor": 60000.0, "unidad": "L"} and inv.fuente.extractor == "pdfplumber:tabla"
    assert c["sustancias[86290-81-5].presion_operacion"].valor["unidad"] == "kgf/cm2"


def test_docx_parrafos_y_tabla_de_equipos(carpeta_proyecto):
    c = campos(extraer(carpeta_proyecto / "datos_promovente_FICTICIO.docx"))
    assert c["proyecto.representante_legal.poder_notarial"].valor.startswith("Escritura")
    assert c["equipos[TQ-01].capacidad"].valor == {"valor": 60000.0, "unidad": "L"}
    assert c["equipos[TQ-02].sustancia"].valor == "Diésel"
    assert c["permisos[PL/00000/EXP/ES/2026-FICTICIO].autoridad"].valor == "CNE"


def test_xlsx_hojas(carpeta_proyecto):
    c = campos(extraer(carpeta_proyecto / "inventario_FICTICIO.xlsx"))
    assert c["nodos[N-01].equipos"].valor == ["TQ-01"]
    assert c["receptores[Escuela Primaria Ficticia].tipo"].valor == "escuela"
    assert c["fechas.abandono_estimado"].valor == "2057-09-01"
    assert c["sustancias[68476-34-6].inventario_maximo"].fuente.ubicacion == "hoja Inventario, fila 4"


def test_kml_y_kmz(carpeta_proyecto, tmp_path):
    c = campos(extraer(carpeta_proyecto / "poligono_FICTICIO.kml"))
    geo = c["ubicacion.poligono_geo"].valor
    assert len(geo["vertices"]) == 5 and geo["datum"] == "WGS84"
    utm = c["ubicacion.poligono_utm"]
    assert utm.valor["zona"] == 14 and "derivado" in utm.fuente.extractor
    assert abs(utm.valor["vertices"][1]["este"] - 580050) < 0.01
    ckmz = campos(extraer(S.crear_kmz(tmp_path / "p.kmz")))
    assert ckmz["ubicacion.poligono_geo"].valor == geo


def test_shp_simple_con_prj(tmp_path):
    c = campos(extraer(S.crear_shp(tmp_path / "predio_ficticio")))
    pol = c["ubicacion.poligono_utm"].valor
    assert pol["zona"] == 14 and pol["hemisferio"] == "N" and pol["datum"] == "WGS84"
    assert len(pol["vertices"]) == 5


def test_shp_sin_prj_no_se_usa(tmp_path):
    shp = S.crear_shp(tmp_path / "predio")
    shp.with_suffix(".prj").unlink()
    ext = extraer(shp)
    assert not ext.candidatos and "sin .prj" in ext.avisos[0]


def test_cuadro_sin_zona_ni_datum_no_se_adivina():
    ext = interpretar_tabla([["Vértice", "X", "Y"], ["1", "580000", "2100000"], ["2", "580050", "2100000"],
                             ["3", "580050", "2100040"]], "plano.pdf")
    assert not ext.candidatos and "sin zona" in ext.avisos[0]


def test_archivo_no_soportado_o_danado_no_tumba_la_ingesta(tmp_path):
    (tmp_path / "roto.pdf").write_bytes(b"no soy un pdf")
    assert "error al leer" in extraer(tmp_path / "roto.pdf").avisos[0]
    assert "no soportado" in extraer(tmp_path / "x.dwg").avisos[0]


def test_ingesta_completa_consistente(expediente_ingestado):
    e = expediente_ingestado
    assert e.proyecto.nombre == S.NOMBRE
    assert e.proyecto.tipo_instalacion == "estacion_servicio"
    assert len(e.sustancias) == 2 and len(e.equipos) == 2 and len(e.nodos) == 2 and len(e.receptores) == 2
    assert e.ubicacion.poligono_utm.area_m2 == 2000
    assert e.coherencia() == []
    # el RFC viene de dos archivos que coinciden: ambas fuentes quedan registradas
    assert {f.archivo for f in e.procedencia["proyecto.rfc"].fuentes} == {
        "memoria_descriptiva_FICTICIA.pdf", "datos_promovente_FICTICIO.docx"}
    # el polígono coincide entre PDF (cuadro de construcción) y KML (derivado)
    assert {f.archivo for f in e.procedencia["ubicacion.poligono_utm"].fuentes} == {
        "memoria_descriptiva_FICTICIA.pdf", "poligono_FICTICIO.kml"}


def test_faltantes_tras_ingesta(expediente_ingestado):
    e = expediente_ingestado
    assert {f.ruta for f in e.faltantes(Instrumento.ARSH)} == {
        "sustancias[86290-81-5].hds", "sustancias[68476-34-6].hds"}
    assert {f.ruta for f in e.faltantes(Instrumento.MIA)} == {"ubicacion.direccion"}
    assert "ubicacion.direccion" in {f.ruta for f in e.faltantes(Instrumento.SASISOPA)}
