"""Régimen SASISOPA por actividad y ARSH de ductos (Guía ARSH 5.1.2). Proyecto FICTICIO."""
import xml.etree.ElementTree as ET

import pytest
import shapefile
from pyproj import Geod

import sinteticos as S
from omega.arsh import DatosFaltantes, exportar_radios, generar_arsh, interacciones
from omega.consecuencias.escenarios import generar_escenarios
from omega.expediente.modelo import Expediente, ResultadoConsecuencia
from omega.sasisopa import generar_paquete
from omega.sasisopa.generador import _texto_docx
from test_sasisopa import _exp as _exp_sas

# (actividad, tipo_instalacion, régimen que aplica o None si queda POR CONFIRMAR)
REGIMEN = [
    ("expendio_publico", "estacion_servicio", "comercial"), ("expendio_publico", "gas_lp", "comercial"),
    ("expendio_publico", "gas_natural", "comercial"),
    ("distribucion", "gas_lp", "comercial"), ("distribucion", "estacion_servicio", "comercial"),
    ("distribucion", "gas_natural", "industrial"), ("distribucion", "otro", None),
    ("almacenamiento", "almacenamiento", "industrial"), ("almacenamiento", "gas_lp", "industrial"),
    ("transporte_ducto", "ducto", "industrial"), ("transporte_ducto", "gas_natural", "industrial"),
    ("procesamiento", "gas_natural", "industrial"), ("otro", "otro", None),
]


@pytest.mark.parametrize("act,tipo,esperado", REGIMEN)
def test_regimen_por_actividad(act, tipo, esperado, tmp_path):
    exp = _exp_sas(tipo)
    exp.proyecto.actividad = act
    for reg in ("comercial", "industrial"):
        if reg == esperado:
            assert generar_paquete(exp, tmp_path / reg, reg)["documentos"]
        else:
            with pytest.raises(DatosFaltantes, match="régimen|confirma"):
                generar_paquete(exp, tmp_path / reg, reg)


def _ducto():
    lat, lon = 19.0, -99.0
    trazo = [{"lat": lat, "lon": lon + i * 0.01} for i in range(5)]  # ~4.2 km hacia el este
    km = Geod(ellps="WGS84").line_length([v["lon"] for v in trazo], [v["lat"] for v in trazo]) / 1000
    exp = Expediente.model_validate({
        "proyecto": {"nombre": S.NOMBRE, "promovente": S.PROMOVENTE, "tipo_instalacion": "ducto",
                     "actividad": "transporte_ducto", "etapa": "operacion"},
        "sustancias": [{"nombre": "Gas natural", "cas": "8006-14-2", "estado_fisico": "gas", "densidad_kg_m3": 50.0}],
        "ducto": {"nombre": "Gasoducto Ficticio", "sustancia": "Gas natural", "origen": "A", "destino": "B", "longitud_km": km,
                  "diametro_in": 12, "espesor_in": 0.25, "presion_diseno": {"valor": 60, "unidad": "bar"},
                  "presion_operacion": {"valor": 50, "unidad": "bar"}, "derecho_via_ancho_m": 10, "trazo": trazo,
                  "valvulas": [{"nombre": "VS-1", "km": 1.0}, {"nombre": "VS-2", "km": 3.0}],
                  "cruces": [{"nombre": "Río Ficticio", "tipo": "cuerpo de agua", "km_inicio": 2.0, "km_fin": 2.1}]},
        "receptores": [{"nombre": "Casa junto al ducto", "tipo": "vivienda", "lat": lat + 0.0005, "lon": lon + 0.02},
                       {"nombre": "Casa lejana", "tipo": "vivienda", "lat": lat + 0.01, "lon": lon + 0.02}],
    })
    return exp


def test_modelo_ducto_valida():
    d = _ducto().ducto
    assert d.tramos() == [(0.0, 1.0), (1.0, 3.0), (3.0, pytest.approx(d.longitud_km))]
    base = d.model_dump(mode="json")
    for cambio in ({"presion_operacion": {"valor": 70, "unidad": "bar"}}, {"trazo": base["trazo"][:1]},
                   {"valvulas": [{"nombre": "X", "km": 99}]}, {"sustancia": "Inexistente"}):
        with pytest.raises(ValueError):
            e = _ducto()
            e.ducto = type(d).model_validate({**base, **cambio})
            Expediente.model_validate(e.model_dump(mode="json"))


def test_faltantes_y_coherencia_ducto():
    e = _ducto()
    assert not [f for f in e.faltantes("ARSH") if f.ruta.startswith("ducto")]
    e.ducto.espesor_in = None
    e.ducto.valvulas = []
    assert {f.ruta for f in e.faltantes("ARSH") if f.ruta.startswith("ducto")} == {"ducto.espesor_in", "ducto.valvulas"}
    e.ducto = None
    assert [f.ruta for f in e.faltantes("ARSH") if f.ruta.startswith("ducto")] == ["ducto"]
    e = _ducto()
    e.ducto.longitud_km = 10
    assert any(p.ruta == "ducto.longitud_km" for p in e.coherencia())


def test_escenarios_de_ducto_entre_valvulas():
    e = _ducto()
    esc = {x.id: x for x in generar_escenarios(e)}
    assert set(esc) == {"Gasoducto Ficticio-PC", "Gasoducto Ficticio-MP20", "Gasoducto Ficticio-AL100"}
    pc, mp, al = esc.values()
    assert (pc.tipo, pc.orificio_pct, mp.orificio_pct, al.orificio_pct) == ("peor_caso", None, 20.0, 100.0)
    # mayor tramo entre válvulas: 1.0-3.0 = 2 km; interior = 12 in - 2*0.25 in
    interior = (12 - 0.5) * 0.0254
    assert pc.inventario_kg == pytest.approx(3.14159265 / 4 * interior ** 2 * 2000 * 50, rel=1e-6)
    assert mp.diametro_orificio_mm == pytest.approx(12 * 25.4 * 0.2) and pc.presion_kpa == pytest.approx(5000)
    e.sustancias[0].densidad_kg_m3 = None
    assert generar_escenarios(e)[0].inventario_kg is None  # sin densidad no se inventa el inventario


def _con_resultados(e):
    e.escenarios = generar_escenarios(e)
    e.resultados_consecuencias = [ResultadoConsecuencia(
        escenario="Gasoducto Ficticio-PC", rad_5_kw_m2_m=300, rad_1_4_kw_m2_m=600, procedencia="PHAST, capturado por X",
        confirmado_hitl3=True, confirmado_por="X")]
    return e


def test_radios_son_buffer_a_lo_largo_del_trazo(tmp_path):
    e = _con_resultados(_ducto())
    r = exportar_radios(e, tmp_path, "r")  # sin polígono: el ducto no necesita centroide
    marcas = ET.parse(r["kml"]).getroot().findall(".//{http://www.opengis.net/kml/2.2}coordinates")
    lons = [float(p.split(",")[0]) for p in marcas[0].text.split()]   # alto riesgo: 300 m
    assert min(lons) < -99.0 - 0.002 and max(lons) > -99.04 + 0.002   # rebasa ambos extremos del trazo
    assert max(lons) - min(lons) > 0.04                                # no es un círculo de 300 m
    with shapefile.Reader(str(r["shp"].with_suffix(""))) as sf:
        b = sf.shape(0).bbox
    assert (b[2] - b[0]) > 4000 and (b[3] - b[1]) < 800                # alargado en Lambert (m)


def test_interacciones_miden_a_la_linea():
    dentro = {(i["receptor"], i["zona"]): i["dentro"] for i in interacciones(_con_resultados(_ducto()))}
    assert dentro[("Casa junto al ducto", "alto_riesgo")] == "si"   # ~55 m del eje, lejos de cualquier extremo
    assert dentro[("Casa lejana", "amortiguamiento")] == "no"        # ~1.1 km del eje


def test_arsh_incluye_5_1_2(tmp_path):
    e = _con_resultados(_ducto())
    t = _texto_docx(generar_arsh(e, tmp_path)["docx"])
    for x in ("5.1.2 Transporte por ductos", "Tabla 3", "Tabla 8", "Tabla 12", "VS-1", "Río Ficticio", "Derecho de vía: 10"):
        assert x in t
    e.ducto = None  # sin ducto los radios caen a círculo: necesita polígono
    e.ubicacion.poligono_geo = {"vertices": [{"lat": 19.0, "lon": -99.0}, {"lat": 19.0, "lon": -98.999},
                                             {"lat": 19.001, "lon": -98.999}, {"lat": 19.0, "lon": -99.0}]}
    a = generar_arsh(e, tmp_path / "sin")
    assert any(f.startswith("ducto (Guía ARSH 5.1.2)") for f in a["faltantes"])
