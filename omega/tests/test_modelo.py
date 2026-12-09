import json

import pytest
from pydantic import ValidationError

from omega.expediente.io import cargar, guardar, resumen
from omega.expediente.modelo import (Equipo, Expediente, Instrumento, NodoProceso, PoligonoGeo, PoligonoUTM,
                                     Sustancia, Ubicacion, cas_valido)
from omega.ingesta.coordenadas import utm_a_geo

CUADRO = [(580000, 2100000), (580050, 2100000), (580050, 2100040), (580000, 2100040), (580000, 2100000)]


def pol_utm(pts=CUADRO, zona=14):
    return PoligonoUTM(zona=zona, datum="WGS84", vertices=[{"este": e, "norte": n} for e, n in pts])


def test_superficie_obra_no_mayor_que_predio():
    Ubicacion(superficie_predio={"valor": 2000, "unidad": "m2"}, superficie_obra={"valor": 0.2, "unidad": "ha"})
    with pytest.raises(ValidationError, match="obra"):
        Ubicacion(superficie_predio={"valor": 2000, "unidad": "m2"}, superficie_obra={"valor": 0.25, "unidad": "ha"})


def test_superficie_con_unidad_de_otra_dimension():
    with pytest.raises(ValidationError, match="area"):
        Ubicacion(superficie_predio={"valor": 2000, "unidad": "m3"})


def test_validacion_al_asignar():
    u = Ubicacion(superficie_predio={"valor": 2000, "unidad": "m2"})
    with pytest.raises(ValidationError):
        u.superficie_obra = {"valor": 3000, "unidad": "m2"}


def test_poligono_cerrado_y_valido():
    assert pol_utm().area_m2 == pytest.approx(2000)
    with pytest.raises(ValidationError, match="cerrado"):
        pol_utm(CUADRO[:-1])
    with pytest.raises(ValidationError, match="inválido"):  # moño: se autointersecta
        pol_utm([(580000, 2100000), (580050, 2100040), (580050, 2100000), (580000, 2100040), (580000, 2100000)])
    with pytest.raises(ValidationError):
        pol_utm([(580000, 2100000), (580050, 2100000), (580000, 2100000)])
    with pytest.raises(ValidationError):
        PoligonoGeo(vertices=[{"lat": 19, "lon": -99}, {"lat": 19.1, "lon": -99}, {"lat": 19.1, "lon": -99.1}])


def test_cas_con_digito_verificador():
    assert cas_valido("7732-18-5") and cas_valido("86290-81-5")
    assert not cas_valido("7732-18-4") and not cas_valido("abc")
    with pytest.raises(ValidationError, match="CAS"):
        Sustancia(nombre="Agua", cas="7732-18-4")


def test_presion_operacion_no_mayor_que_diseno_en_distintas_unidades():
    Equipo(tag="TQ-1", presion_diseno={"valor": 1, "unidad": "kg/cm2"}, presion_operacion={"valor": 14, "unidad": "psi"})
    with pytest.raises(ValidationError, match="presión de operación"):
        Equipo(tag="TQ-1", presion_diseno={"valor": 1, "unidad": "kg/cm2"},
               presion_operacion={"valor": 15, "unidad": "psi"})
    with pytest.raises(ValidationError, match="presion"):
        Equipo(tag="TQ-1", presion_diseno={"valor": 1, "unidad": "°C"})


def test_integridad_referencial_y_duplicados():
    s = Sustancia(nombre="Gasolina", cas="86290-81-5")
    Expediente(sustancias=[s], equipos=[Equipo(tag="TQ-1", sustancia="gasolina")])
    Expediente(sustancias=[s], equipos=[Equipo(tag="TQ-1", sustancia="86290-81-5")])
    with pytest.raises(ValidationError, match="no está en el expediente"):
        Expediente(sustancias=[s], equipos=[Equipo(tag="TQ-1", sustancia="Diésel")])
    with pytest.raises(ValidationError, match="duplicado"):
        Expediente(equipos=[Equipo(tag="TQ-1"), Equipo(tag="TQ-1")])
    with pytest.raises(ValidationError, match="nodo N-1"):
        Expediente(nodos=[NodoProceso(id="N-1", equipos=["TQ-9"])])


def test_rfc_y_cedula():
    e = Expediente()
    e.proyecto.rfc = "gfp 010101 ab1"
    assert e.proyecto.rfc == "GFP010101AB1"
    with pytest.raises(ValidationError):
        e.proyecto.rfc = "XXX"
    with pytest.raises(ValidationError):
        e.proyecto.responsable_tecnico.cedula = "12A"


def test_fechas_en_orden():
    from omega.expediente.modelo import Fechas
    with pytest.raises(ValidationError, match="fuera de orden"):
        Fechas(inicio_construccion="2027-03-01", inicio_operacion="2027-01-01")


def test_faltantes_por_instrumento_son_distintos():
    e = Expediente()
    rutas = {i: {f.ruta for f in e.faltantes(i)} for i in Instrumento}
    assert "nodos" in rutas[Instrumento.ARSH] and "nodos" not in rutas[Instrumento.MIA]
    assert "fechas.abandono_estimado" in rutas[Instrumento.MIA]
    assert "fechas.abandono_estimado" not in rutas[Instrumento.ARSH]
    assert "permisos" in rutas[Instrumento.SASISOPA] and "permisos" not in rutas[Instrumento.ARSH]
    assert all("proyecto.rfc" in r for r in rutas.values())
    # cada faltante cita su insumo de 04_insumos
    assert all(f.insumo for f in e.faltantes("ARSH"))


def test_faltantes_de_detalle_en_sustancias_y_equipos():
    e = Expediente(sustancias=[Sustancia(nombre="Gasolina", cas="86290-81-5")], equipos=[Equipo(tag="TQ-1")])
    rutas = {f.ruta for f in e.faltantes("ARSH")}
    assert "sustancias[86290-81-5].inventario_maximo" in rutas
    assert "equipos[TQ-1].presion_diseno" in rutas
    assert "sustancias" not in rutas


def test_coherencia_area_zona_y_utm_vs_geo():
    e = Expediente()
    e.ubicacion.poligono_utm = pol_utm()
    e.ubicacion.superficie_predio = {"valor": 2500, "unidad": "m2"}
    assert any("superficie del predio" in p.mensaje for p in e.coherencia())
    e.ubicacion.superficie_predio = {"valor": 2000, "unidad": "m2"}
    geo = [utm_a_geo(x, y, 14) for x, y in CUADRO]
    e.ubicacion.poligono_geo = PoligonoGeo(vertices=[{"lat": la, "lon": lo} for la, lo in geo])
    assert e.coherencia() == []
    geo_mal = [(la + 0.0001, lo) for la, lo in geo]  # ~11 m al norte
    e.ubicacion.poligono_geo = PoligonoGeo(vertices=[{"lat": la, "lon": lo} for la, lo in geo_mal])
    assert any(p.severidad == "error" and "difieren" in p.mensaje for p in e.coherencia())
    e.ubicacion.poligono_geo = None
    e2 = Expediente(ubicacion={"poligono_utm": pol_utm(zona=13).model_dump(),
                               "poligono_geo": {"vertices": [{"lat": la, "lon": lo} for la, lo in geo]}})
    assert any("zona UTM" in p.mensaje for p in e2.coherencia())


def test_coherencia_inventario_vs_capacidad():
    e = Expediente(sustancias=[Sustancia(nombre="Gasolina", cas="86290-81-5",
                                         inventario_maximo={"valor": 70, "unidad": "m3"})],
                   equipos=[Equipo(tag="TQ-1", sustancia="Gasolina", capacidad={"valor": 60000, "unidad": "L"})])
    assert any("excede" in p.mensaje for p in e.coherencia())
    e.sustancias[0].inventario_maximo = {"valor": 60, "unidad": "m3"}
    assert e.coherencia() == []


def test_guardar_cargar_ida_y_vuelta(tmp_path, expediente_ingestado):
    ruta = guardar(expediente_ingestado, tmp_path)
    assert ruta.name == "expediente.json"
    json.loads(ruta.read_text())
    assert cargar(ruta) == expediente_ingestado
    texto = resumen(expediente_ingestado)
    assert "Estación de Servicio Ficticia Prueba Uno" in texto and "TQ-01" in texto


def test_confirmacion_hitl1(expediente_ingestado):
    e = expediente_ingestado
    assert "proyecto.rfc" in e.pendientes_hitl1()
    e.confirmar("proyecto.rfc", "Revisor Ficticio")
    assert "proyecto.rfc" not in e.pendientes_hitl1()
    assert e.procedencia["proyecto.rfc"].confirmado_por == "Revisor Ficticio"
