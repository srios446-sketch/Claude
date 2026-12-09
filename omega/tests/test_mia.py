"""H6 · MIA-P. Expediente sintético de PROYECTO FICTICIO."""
import json
import re

import pytest
import shapefile
from docx import Document
from openpyxl import load_workbook

import sinteticos as S
from omega.cli import main
from omega.expediente.io import guardar
from omega.expediente.modelo import Expediente
from omega.expediente.unidades import Cantidad
from omega.ingesta.kml import extraer_kml
from omega.ingesta.shp import extraer_shp
from omega.mia import DatosFaltantes, cargar_estructura, cuartillas, generar_mia, validar_resumen
from omega.sasisopa.generador import PROHIBIDOS, _texto_docx


def _exp() -> Expediente:
    return Expediente.model_validate({
        "proyecto": {"nombre": S.NOMBRE, "promovente": S.PROMOVENTE, "rfc": S.RFC,
                     "domicilio": "Calle Ficticia 1", "correo": "contacto@ficticio.invalid",
                     "representante_legal": {"nombre": S.REPRESENTANTE, "poder_notarial": "Escritura ficticia 0"},
                     "responsable_tecnico": {"nombre": S.RESPONSABLE, "cedula": S.CEDULA, "rfc": "RTF010101AB1"},
                     "tipo_instalacion": "estacion_servicio"},
        "ubicacion": {"direccion": "Calle Ficticia 1", "municipio": "Municipio Ficticio", "estado": "Estado Ficticio",
                      "poligono_utm": {"zona": S.ZONA, "datum": S.DATUM,
                                       "vertices": [{"id": i, "este": e, "norte": n} for i, e, n in S.VERTICES_UTM + S.VERTICES_UTM[:1]]},
                      "superficie_predio": Cantidad(valor=2000, unidad="m2").model_dump(),
                      "superficie_obra": Cantidad(valor=1450, unidad="m2").model_dump()},
        "sustancias": [{"nombre": "Gasolina", "cas": "86290-81-5",
                        "inventario_maximo": Cantidad(valor=60000, unidad="L").model_dump(), "estado_fisico": "liquido"}],
        "equipos": [{"tag": "TQ-01", "tipo": "Tanque subterráneo", "capacidad": Cantidad(valor=60000, unidad="L").model_dump(),
                     "sustancia": "Gasolina"}],
        "fechas": {"inicio_preparacion": "2027-01-10", "inicio_construccion": "2027-02-01",
                   "inicio_operacion": "2027-08-01", "abandono_estimado": "2047-08-01"},
    })


@pytest.fixture(scope="module")
def mia(tmp_path_factory):
    return generar_mia(_exp(), tmp_path_factory.mktemp("mia"))


def test_estructura_ocho_capitulos():
    est = cargar_estructura()
    assert [c["numero"] for c in est["capitulos"]] == ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
    ids = {s["id"]: s for c in est["capitulos"] for s in c["subapartados"]}
    for i in ("II.5.2", "III.1", "III.11", "IV.3", "IV.4", "V.5", "VI.5", "VII.4", "VIII.1.1.VP", "VIII.1.6", "VIII.1.5.e"):
        assert i in ids, i
    assert ids["II.5.2"]["aplica_si"] and "VIII.1.5" in ids["VIII.1.5"]["fundamento"]
    for i in ("III.5", "III.6", "III.8", "IV.1", "VIII.1.1", "VIII.1.2", "I.1.4"):  # mixtos o HITL, nunca solo expediente
        assert "responsable" in ids[i], i
    assert "POR CONFIRMAR" not in json.dumps(est)
    for c in est["capitulos"]:
        for s in c["subapartados"]:
            assert s["fuente"] in ("expediente", "capa oficial", "HITL") and s["fundamento"]
            assert "responsable" in s or s["fuente"] == "expediente"
            assert ("pendiente" in s) <= (s["fuente"] == "expediente")


def test_genera_todo_y_nombre_identico(mia):
    for k in ("docx", "leopold", "resumen", "reporte", "shp", "kml"):
        assert mia[k].exists(), k
    nombre = S.NOMBRE
    assert nombre in _texto_docx(mia["docx"]) and nombre in _texto_docx(mia["resumen"])
    wb = load_workbook(mia["leopold"])
    assert all(wb[h]["A1"].value == nombre for h in ("Magnitud", "Importancia"))
    assert nombre in wb["Instrucciones"]["B1"].value
    assert nombre in mia["kml"].read_text(encoding="utf-8")
    assert nombre in mia["reporte"].read_text(encoding="utf-8")


def test_sin_marcadores_sin_llenar_y_datos_en_docx(mia):
    for k in ("docx", "resumen"):
        t = _texto_docx(mia[k])
        for m in PROHIBIDOS + ("None", "FALTA EN EXPEDIENTE"):
            assert m not in t, (k, m)
    t = _texto_docx(mia["docx"])
    for esperado in (S.PROMOVENTE, S.RFC, "TQ-01", "86290-81-5", "580000.000", "Lambert", "Capítulo VIII", "1,450"):
        assert esperado.replace(",", "") in t.replace(",", ""), esperado
    assert mia["faltantes"] == [] or all("ubicacion" not in f or "geo" in f for f in mia["faltantes"])


def test_hitl_marcadas_y_listadas_en_reporte(mia):
    t = _texto_docx(mia["docx"])
    assert t.count("SECCIÓN HITL: la redacta y firma") >= len(mia["hitl"])
    assert f"la redacta y firma {S.RESPONSABLE}" in t
    rep = mia["reporte"].read_text(encoding="utf-8")
    assert len(mia["hitl"]) >= 20
    for h in mia["hitl"]:
        assert f"| {h['id']} |" in rep
    assert not re.search(r"\| (I\.1\.1|I\.2\.2|II\.5\.1) \|", rep)  # lo que sale del expediente no es HITL


def test_leopold_celdas_vacias(mia):
    wb = load_workbook(mia["leopold"])
    for h in ("Magnitud", "Importancia"):
        ws = wb[h]
        celdas = [c.value for fila in ws.iter_rows(min_row=6, min_col=3) for c in fila]
        assert celdas and all(v is None for v in celdas)
        acts = [r[1].value for r in ws.iter_rows(min_row=6) if r[1].value]
        assert any("TQ-01" in a for a in acts) and any("Gasolina" in a for a in acts)


def test_shp_y_kml_lambert_wgs84(mia):
    assert "LCC" in extraer_shp(mia["shp"]).avisos[0]  # la ingesta reconoce la Lambert pero no la importa (solo UTM/geo)
    k = extraer_kml(mia["kml"])
    geo = next(c for c in k.candidatos if c.campo == "ubicacion.poligono_geo").valor["vertices"]
    assert len(geo) == 5
    with shapefile.Reader(str(mia["shp"])) as r:
        x, y = r.shape(0).points[0]
    assert 2_000_000 < x < 3_500_000  # falso este 2,500,000 m de la Lambert de la guía
    assert "Lambert" in mia["shp"].with_suffix(".prj").read_text()


def test_resumen_limite_20_cuartillas(mia, tmp_path):
    assert mia["resumen_ok"] and mia["resumen_cuartillas"] <= 20
    d = Document()
    d.add_paragraph("x" * (1800 * 20 + 1))
    d.save(tmp_path / "largo.docx")
    assert validar_resumen(tmp_path / "largo.docx") == (21, False)
    assert cuartillas("x" * 1800) == 1


def test_falla_sin_nombre_y_marca_faltantes(tmp_path):
    with pytest.raises(DatosFaltantes):
        generar_mia(Expediente(), tmp_path / "a")
    exp = _exp()
    exp.proyecto.rfc = None
    r = generar_mia(exp, tmp_path / "b")
    assert "proyecto.rfc" in r["faltantes"]
    assert "FALTA EN EXPEDIENTE: proyecto.rfc" in _texto_docx(r["docx"])


def test_cli_mia_generar(tmp_path):
    ruta = tmp_path / "expediente.json"
    guardar(_exp(), ruta)
    assert main(["--expediente", str(ruta), "mia", "generar", "--salida", str(tmp_path / "out")]) == 0
    assert (tmp_path / "out" / "Reporte_HITL.md").exists()


def test_mia_regional_ids_de_la_guia_015(tmp_path):
    ids = [s["id"] for c in cargar_estructura("regional")["capitulos"] for s in c["subapartados"]]
    assert ids == [h.split(" ", 1)[0] for h in (p.text for p in Document(str(generar_mia(_exp(), tmp_path, modalidad="regional")["docx"])).paragraphs
                                                  if p.style.name == "Heading 2")]
    assert {"II.1.2", "II.2.10", "IV.2", "V.5", "V.6"} <= set(ids) and not {"II.5.1", "II.9"} & set(ids)
    assert ids.index("V.4") < ids.index("V.5") < ids.index("V.6") and ids.index("II.2.9") < ids.index("II.2.10")
    with pytest.raises(ValueError):
        cargar_estructura("otra")
    (tmp_path / "t").mkdir()
    (tmp_path / "t" / "tramite.json").write_text('{"homoclave": "ASEA-00-024"}', encoding="utf-8")
    assert "regional" in Document(str(generar_mia(_exp(), tmp_path / "t")["docx"])).core_properties.subject  # sale del trámite
