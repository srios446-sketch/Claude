import xml.etree.ElementTree as ET

import pytest
from openpyxl import load_workbook

import sinteticos as S
from omega.arsh import (DatosFaltantes, ErrorHazop, SinResultadosConfirmados, escenarios_de_hazop, exportar_radios,
                        generar_arsh, generar_ppa, importar, interacciones, plantilla)
from omega.cli import main
from omega.expediente.io import cargar, guardar
from omega.expediente.modelo import Expediente, ResultadoConsecuencia
from omega.sasisopa.generador import _texto_docx


def _exp() -> Expediente:
    return Expediente.model_validate({
        "proyecto": {"nombre": S.NOMBRE, "promovente": S.PROMOVENTE, "rfc": S.RFC, "domicilio": "Calle Ficticia 1",
                     "representante_legal": {"nombre": S.REPRESENTANTE},
                     "responsable_tecnico": {"nombre": S.RESPONSABLE}, "tipo_instalacion": "estacion_servicio",
                     "etapa": "operacion"},
        "ubicacion": {"direccion": "Calle Ficticia 1", "municipio": "M", "estado": "E",
                      "poligono_utm": {"zona": S.ZONA, "datum": S.DATUM,
                                       "vertices": [{"id": i, "este": e, "norte": n} for i, e, n in S.VERTICES_UTM + S.VERTICES_UTM[:1]]}},
        "sustancias": [{"nombre": "Gasolina", "cas": "86290-81-5", "estado_fisico": "liquido"}],
        "equipos": [{"tag": "TQ-01", "tipo": "Tanque", "sustancia": "Gasolina"}],
        "nodos": [{"id": "N1", "descripcion": "Tanque", "equipos": ["TQ-01"]}],
        "receptores": [{"nombre": "Vecino cercano", "tipo": "vivienda", "distancia_m": 30},
                       {"nombre": "Escuela lejana", "tipo": "escuela", "distancia_m": 900}],
    })


def _xlsx(ruta, filas):
    from omega.arsh.hazop import COLUMNAS
    from openpyxl import Workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "HAZOP"
    ws.append(COLUMNAS)
    for f in filas:
        ws.append(f)
    wb.save(ruta)
    return ruta


ALTO = ["N1", "Más flujo", "Sobrellenado", "Derrame", "Sensor", 4, 4, None, "Instalar paro por alto nivel", "Flujo", "Más", None, "ambiente"]
BAJO = ["N1", "Menos flujo", "Bomba", "Paro", "Alarma", 1, 2, None, None, "Flujo", "Menos", None, "personal"]


def _confirmado(exp):
    exp.resultados_consecuencias = [ResultadoConsecuencia(
        escenario="HZ-N1-1", rad_5_kw_m2_m=20, rad_1_4_kw_m2_m=45, sob_1_psi_m=15, idlh_m=60, procedencia="PHAST, capturado por X",
        confirmado_hitl3=True, confirmado_por="X")]
    return exp


def test_plantilla_tiene_hojas(tmp_path):
    wb = load_workbook(plantilla(_exp(), tmp_path / "p.xlsx"))
    assert wb.sheetnames == ["HAZOP", "Nodos", "Escalas", "Matriz"]
    assert [c.value for c in wb["HAZOP"][1]][-4:] == ["parametro", "palabra_guia", "origen", "receptor"]


def test_importar_sin_confirmacion_falla(tmp_path):
    x = _xlsx(tmp_path / "h.xlsx", [ALTO])
    with pytest.raises(ErrorHazop, match="HITL 2"):
        importar(_exp(), x, "Ana", confirmado=False)
    with pytest.raises(ErrorHazop, match="HITL 2"):
        importar(_exp(), x, " ", confirmado=True)


def test_importar_rechaza_datos_invalidos(tmp_path):
    malo = ["N9", "d", "c", "k", None, 7, 2, None, None, None, None, None, "marte"]
    with pytest.raises(ErrorHazop) as e:
        importar(_exp(), _xlsx(tmp_path / "h.xlsx", [malo]), "Ana", True)
    assert "nodo 'N9'" in str(e.value) and "frecuencia=7" in str(e.value) and "receptor 'marte'" in str(e.value)
    sin_rec = ALTO[:8] + [None] + ALTO[9:]
    with pytest.raises(ErrorHazop, match="exige recomendación"):
        importar(_exp(), _xlsx(tmp_path / "h2.xlsx", [sin_rec]), "Ana", True)


def test_alto_pasa_a_escenario_riesgo(tmp_path):
    exp = importar(_exp(), _xlsx(tmp_path / "h.xlsx", [ALTO, BAJO]), "Ana", True)
    assert len(exp.hazop) == 2 and exp.hazop[0].confirmado_por == "Ana"
    assert [e.id for e in exp.escenarios] == ["HZ-N1-1"]
    e = exp.escenarios[0]
    assert (e.tag, e.sustancia, e.tipo, e.cas) == ("TQ-01", "Gasolina", "alterno", "86290-81-5")
    assert escenarios_de_hazop(exp)[0].id == e.id


def test_radios_kml_valido_y_shp(tmp_path):
    exp = _confirmado(_exp())
    r = exportar_radios(exp, tmp_path, "r")
    marcas = ET.parse(r["kml"]).getroot().findall(".//{http://www.opengis.net/kml/2.2}Placemark")
    assert len(marcas) == 2  # alto riesgo y amortiguamiento
    assert r["shp"].exists() and "6372" in r["shp"].with_suffix(".prj").read_text() or r["shp"].with_suffix(".prj").exists()
    from omega.arsh.radios import radios
    assert {(x["zona"], x["radio_m"]) for x in radios(exp)} == {("alto_riesgo", 60), ("amortiguamiento", 45)}


def test_interacciones(tmp_path):
    dentro = {(i["receptor"], i["zona"]): i["dentro"] for i in interacciones(_confirmado(_exp()))}
    assert dentro[("Vecino cercano", "alto_riesgo")] == "si" and dentro[("Escuela lejana", "amortiguamiento")] == "no"
    sin = _confirmado(_exp())
    sin.receptores = []
    assert interacciones(sin) is None


def test_sin_hitl3_generar_falla(tmp_path):
    for fn in (generar_arsh, generar_ppa):
        with pytest.raises(SinResultadosConfirmados, match="HITL 3"):
            fn(_exp(), tmp_path)
    sin_confirmar = _exp()
    sin_confirmar.resultados_consecuencias = [ResultadoConsecuencia(escenario="HZ-N1-1", rad_5_kw_m2_m=5, procedencia="P")]
    with pytest.raises(SinResultadosConfirmados):
        generar_arsh(sin_confirmar, tmp_path)
    assert not list(tmp_path.glob("*.docx"))


def test_generar_todo_y_cli(tmp_path):
    exp = _confirmado(importar(_exp(), _xlsx(tmp_path / "h.xlsx", [ALTO, BAJO]), "Ana", True))
    a = generar_arsh(exp, tmp_path / "a")
    t = _texto_docx(a["docx"])
    assert S.NOMBRE in t and "Capítulo 10" in t and "Instalar paro por alto nivel" in t and "Vecino cercano" in t
    assert a["kml"].exists() and a["reporte"].exists() and a["hitl"]
    p = generar_ppa(exp, tmp_path / "p")
    tp = _texto_docx(p["docx"])
    assert "Programa para la Prevención de Accidentes" in tp and "FALTA EN EXPEDIENTE: brigadas" in tp
    assert "FALTA EN EXPEDIENTE: proyecto.curr" in tp and "Tabla 6. Plan de Acción" in tp and "HZ-N1-1" in tp
    assert "escalas.json" not in tp and "escalas.json" not in t and "Tabla 29" in t and "Tabla 16" in t and "Tabla 28" in t
    assert "Guía PPA ASEA 011" in p["reporte"].read_text(encoding="utf-8") and "4.1-4.5" not in p["reporte"].read_text(encoding="utf-8")
    assert "POR CONFIRMAR" in p["reporte"].read_text(encoding="utf-8")
    # CLI
    ruta = tmp_path / "expediente.json"
    guardar(_confirmado(_exp()), ruta)
    h = _xlsx(tmp_path / "h2.xlsx", [ALTO])
    assert main(["--expediente", str(ruta), "arsh", "hazop-importar", str(h), "--persona", "Ana"]) == 1
    assert main(["--expediente", str(ruta), "arsh", "hazop-importar", str(h), "--persona", "Ana", "--confirmo"]) == 0
    assert len(cargar(ruta).hazop) == 1
    assert main(["--expediente", str(ruta), "arsh", "generar", "--salida", str(tmp_path / "c")]) == 0
    assert main(["--expediente", str(ruta), "ppa", "generar", "--salida", str(tmp_path / "d")]) == 0


# ---- borrador con IA (cliente simulado; sin llamadas reales)
from types import SimpleNamespace

from omega.arsh.borrador import ErrorBorrador, borrador_hazop


def _cliente(filas):
    bloque = SimpleNamespace(type="tool_use", input={"filas": filas})
    return SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: SimpleNamespace(content=[bloque])))


FILA_IA = {"nodo": "N1", "parametro": "Flujo", "palabra_guia": "Más", "desviacion": "Más flujo", "causa": "Sobrellenado",
           "consecuencia": "Derrame", "salvaguardas": "Sensor", "frecuencia": 4, "severidad": 4,
           "recomendacion": "Paro por alto nivel", "receptor": "ambiente"}


def _exp_ia():
    e = _exp()
    e.proyecto.descripcion = "Recepción y despacho de gasolina."
    return e


def test_borrador_valido_escribe_xlsx_con_origen(tmp_path):
    exp = _exp_ia()
    filas = borrador_hazop(exp, _cliente([FILA_IA]))
    assert filas[0].origen == "BORRADOR IA" and filas[0].confirmado_por is None
    ws = load_workbook(plantilla(exp, tmp_path / "b.xlsx", filas=filas))["HAZOP"]
    assert ws["L1"].value == "origen" and ws["M2"].value == "ambiente" and ws["L2"].value == "BORRADOR IA" and ws["K2"].value == "Más"
    assert importar(exp, tmp_path / "b.xlsx", "Ana", True).hazop[0].origen == "BORRADOR IA"  # sigue pasando por HITL 2
    with pytest.raises(ErrorHazop, match="HITL 2"):
        importar(exp, tmp_path / "b.xlsx", "Ana", False)


def test_borrador_invalido_se_rechaza():
    for malo in ({**FILA_IA, "nodo": "N9"}, {**FILA_IA, "frecuencia": 9}, {**FILA_IA, "recomendacion": ""},
                 {k: v for k, v in FILA_IA.items() if k != "causa"}):
        with pytest.raises(ErrorBorrador):
            borrador_hazop(_exp_ia(), _cliente([malo]))


def test_borrador_sin_llave_o_sin_descripcion(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(ErrorBorrador, match="ANTHROPIC_API_KEY"):
        borrador_hazop(_exp_ia())
    with pytest.raises(ErrorBorrador, match="descripcion"):
        borrador_hazop(_exp(), _cliente([FILA_IA]))


def test_fuentes_pendientes_bloquean_y_escalas_son_datos(tmp_path):
    from omega.arsh.hazop import escalas, pendiente
    esc = escalas()
    assert set(pendiente(esc)) == set(esc["fuentes"])
    esc["fuentes"] = {k: "Base de datos propia del Regulado" for k in esc["fuentes"]}
    assert pendiente(esc) == []
    exp = _confirmado(importar(_exp(), _xlsx(tmp_path / "h.xlsx", [ALTO]), "Ana", True))
    t = _texto_docx(generar_arsh(exp, tmp_path / "a", escalas=esc)["docx"])
    assert "Base de datos propia del Regulado" in t and "FUENTE PENDIENTE" not in t
