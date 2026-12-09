"""Punta a punta por la CLI con datos SINTÉTICOS (proyecto FICTICIO). No toca escalas.json real."""
import json
from datetime import date
import shutil
from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook

import sinteticos as S
from omega.arsh import hazop as H
from omega.arsh.hazop import COLUMNAS as COL_HAZOP
from omega.cli import main
from omega.consecuencias.resultados import COLUMNAS as COL_RES
from omega.expediente.io import cargar, guardar
from omega.sasisopa.generador import _texto_docx

# atajo: el expediente no tiene comando CLI para dirección ni HDS; se capturan con cargar/guardar (HITL 1 humano en la vida real)
HDS = "HDS_FICTICIA.pdf"


def _xlsx(ruta: Path, enc, filas, hoja="Sheet") -> Path:
    wb = Workbook()
    ws = wb.active
    ws.title = hoja
    ws.append(enc)
    for f in filas:
        ws.append(f)
    wb.save(ruta)
    return ruta


def test_punta_a_punta(carpeta_proyecto, tmp_path, capsys, monkeypatch):
    t = tmp_path
    carpeta = t / "proyecto"
    shutil.copytree(carpeta_proyecto, carpeta)
    S.crear_xlsx(carpeta / "inventario_rev_B_FICTICIO.xlsx", inventario_gasolina=80000)  # provoca conflicto
    exp = str(t / "expediente.json")
    cli = lambda *a: main(["--expediente", exp, *map(str, a)])  # noqa: E731

    # 1-3 expediente, ingesta, resolver conflicto con persona
    assert cli("nuevo", "--nombre", S.NOMBRE, "--tipo", "estacion_servicio") == 0
    assert cli("ingesta", carpeta) == 1
    assert cli("resolver", "C001", "--valor", '{"valor": 60000, "unidad": "L"}', "--persona", "Revisor Ficticio") == 0
    assert cli("conflictos") == 0
    e = cargar(exp)
    e.ubicacion.direccion = "Calle Ficticia 123"
    for s in e.sustancias:
        s.hds = HDS
    e.fechas.fecha_arsh = date(2026, 6, 1)
    for p in e.permisos:
        p.vigencia, p.actividad = date(2036, 1, 1), "Expendio al público"
    guardar(e, exp)

    # 4 escenarios exportar
    assert cli("escenarios", "exportar", "--salida", t / "esc.xlsx") == 0
    ids = [s.id for s in cargar(exp).escenarios]
    assert len(ids) == 6 and (t / "esc.xlsx").exists()

    # 5 resultados importar (HITL 3): sin --confirmo se rechaza, con --confirmo se guarda
    res = _xlsx(t / "res.xlsx", COL_RES, [[i, "m", 20, 45, 15, 25, 60, 90] for i in ids])
    assert cli("resultados", "importar", res, "--persona", "Analista Ficticio") == 1
    assert not cargar(exp).resultados_consecuencias
    assert cli("resultados", "importar", res, "--persona", "Analista Ficticio", "--confirmo") == 0
    assert all(r.confirmado_hitl3 for r in cargar(exp).resultados_consecuencias)

    # 6 HAZOP: plantilla -> llenado sintético -> importar (HITL 2)
    plant = t / "hazop_plantilla.xlsx"
    assert cli("arsh", "hazop-plantilla", "--salida", plant) == 0
    ws = load_workbook(plant)["HAZOP"]
    assert [c.value for c in ws[1]] == COL_HAZOP
    fila = ["N-01", "Más flujo", "Sobrellenado", "Derrame", "Sensor", 4, 4, None, "Instalar paro por alto nivel",
            "Flujo", "Más", None, "ambiente"]
    lleno = _xlsx(t / "hazop.xlsx", COL_HAZOP, [fila], "HAZOP")
    assert cli("arsh", "hazop-importar", lleno, "--persona", "Facilitador Ficticio") == 1
    assert cli("arsh", "hazop-importar", lleno, "--persona", "Facilitador Ficticio", "--confirmo") == 0
    e = cargar(exp)
    assert len(e.hazop) == 1 and any(s.id.startswith("HZ-") for s in e.escenarios)
    assert len(e.resultados_consecuencias) == 6  # HITL 3 sobrevive a HITL 2

    # 7 escalas con fuente sintética en copia temporal (escalas.json real intacto)
    real = Path(H.__file__).with_name("escalas.json")
    antes = real.read_bytes()
    esc = json.loads(real.read_text(encoding="utf-8"))
    assert H.pendiente(esc)
    esc["fuentes"] = {k: "Fuente sintética de prueba" for k in esc["fuentes"]}
    copia = t / "escalas_copia.json"
    copia.write_text(json.dumps(esc, ensure_ascii=False), encoding="utf-8")
    original = H.escalas
    monkeypatch.setattr(H, "escalas", lambda ruta=None: original(ruta or copia))

    # 8 generar los cuatro instrumentos
    capsys.readouterr()
    assert cli("mia", "generar", "--salida", t / "mia") == 0
    assert cli("arsh", "generar", "--salida", t / "arsh") == 0
    assert cli("ppa", "generar", "--salida", t / "ppa") == 0
    assert cli("sasisopa", "generar", "--regimen", "industrial", "--salida", t / "sasisopa") == 0
    assert real.read_bytes() == antes
    for ruta in ("mia/Reporte_HITL.md", "arsh/Reporte_HITL_ARSH.md", "ppa/Reporte_HITL_PPA.md"):
        assert (t / ruta).exists(), ruta
    assert list((t / "mia").glob("*.docx")) and list((t / "arsh").glob("*.docx")) and list((t / "arsh").glob("*.kml"))
    assert list((t / "ppa").glob("*.docx")) and list((t / "sasisopa").glob("*.docx")) and list((t / "sasisopa").glob("*.zip"))
    assert "Fuente sintética de prueba" in _texto_docx(next((t / "arsh").glob("*.docx")))

    # 9 validar por instrumento: HITL sin firmar -> NO_EXPORTAR con reglas esperadas
    por_instr = {"MIA": "mia", "ARSH": "arsh", "ERA": "arsh", "PPA": "ppa", "SASISOPA": "sasisopa"}
    motivos = {}
    for instr, sub in por_instr.items():
        capsys.readouterr()
        assert cli("validar", "--instrumento", instr, "--carpeta", t / sub, "--json") == 1, instr
        rep = json.loads(capsys.readouterr().out)
        assert rep["instrumento"] == instr and rep["resultado"] == "NO_EXPORTAR", instr
        motivos[instr] = rep["motivos"]
    # reglas esperadas por instrumento (HITL sin firmar, sin homoclave/pago)
    assert any("M02" in m and "HITL" in m for m in motivos["MIA"])
    for instr in ("MIA", "ARSH", "ERA", "PPA", "SASISOPA"):
        assert any(m.startswith("T07") and "falta firma" in m for m in motivos[instr]), instr
        assert any(m.startswith("T06") for m in motivos[instr]), instr
    for instr in ("ARSH", "ERA", "PPA"):
        assert any(m.startswith("T05") for m in motivos[instr]), instr
