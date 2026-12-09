"""Reglas H7 de MIA, ARSH y PPA: un caso que pasa y uno que falla por instrumento (PROYECTO FICTICIO)."""

from datetime import date

import pytest
from docx import Document

from omega.arsh import generar_arsh, generar_ppa, importar
from omega.expediente.modelo import ResultadoConsecuencia
from omega.mia import generar_mia
from omega.validador import compuerta
from omega.validador.base import REGISTRO

import test_arsh as TA
import test_mia as TM
from test_validador import hacer_tr


def estados(exp, carpeta, inst, prefijo):
    rep = compuerta(exp, carpeta, inst, hacer_tr(), date(2027, 2, 2))
    return {r.id: r.estado for r in rep.resultados if r.id[0] == prefijo}, rep


def _limpiar_hitl(ruta):
    d = Document(str(ruta))
    for t in d.tables:
        if t.rows[0].cells[0].text.startswith("SECCIÓN HITL"):
            t._element.getparent().remove(t._element)
    d.save(str(ruta))


def test_mia_pasa_y_falla(tmp_path):
    r = generar_mia(TM._exp(), tmp_path)
    e, rep = estados(TM._exp(), tmp_path, "MIA", "M")
    assert e["M02"] == "FALLA" and e["M06"] == "FALLA" and rep.resultado == "NO_EXPORTAR"  # HITL pendiente, sin versión pública
    assert e["M01"] == e["M03"] == e["M04"] == e["M05"] == "PASA"
    _limpiar_hitl(r["docx"])
    (tmp_path / "MIA_version_publica.docx").write_bytes(r["docx"].read_bytes())
    e, _ = estados(TM._exp(), tmp_path, "MIA", "M")
    assert set(e.values()) == {"PASA"}
    r["shp"].with_suffix(".prj").unlink()
    r["kml"].unlink()
    assert estados(TM._exp(), tmp_path, "MIA", "M")[0]["M04"] == "FALLA"


def test_mia_orden_de_subapartados(tmp_path):
    r = generar_mia(TM._exp(), tmp_path)
    d = Document(str(r["docx"]))
    hs = [p for p in d.paragraphs if p.style.name == "Heading 2"]
    hs[1]._element.getparent().remove(hs[1]._element)
    d.save(str(r["docx"]))
    assert estados(TM._exp(), tmp_path, "MIA", "M")[0]["M01"] == "FALLA"


def _arsh_listo(tmp_path):
    exp = TA._confirmado(importar(TA._exp(), TA._xlsx(tmp_path / "h.xlsx", [TA.ALTO, TA.BAJO]), "Ana", True))
    r = generar_arsh(exp, tmp_path / "a")
    return exp, r


def test_arsh_pasa_y_falla(tmp_path):
    exp, r = _arsh_listo(tmp_path)
    e, _ = estados(exp, tmp_path / "a", "ARSH", "A")
    assert e == {"A01": "PASA", "A02": "PASA", "A03": "PASA", "A04": "PASA", "A05": "FALLA", "A06": "FALLA"}  # firmas vacías; fuentes de escalas pendientes
    d = Document(str(r["docx"]))
    for t in d.tables:
        if [c.text for c in t.rows[0].cells] == ["Función", "Nombre", "Firma"]:
            for f in t.rows[1:]:
                f.cells[1].text, f.cells[2].text = "Persona Ficticia", "firmado"
    d.save(str(r["docx"]))
    assert estados(exp, tmp_path / "a", "ARSH", "A")[0]["A05"] == "PASA"
    exp.resultados_consecuencias[0].confirmado_hitl3 = False
    exp.hazop[0].confirmado_por = None
    e, rep = estados(exp, tmp_path / "a", "ARSH", "A")
    assert e["A01"] == e["A02"] == "FALLA" and rep.resultado == "NO_EXPORTAR"


def test_arsh_radios_distintos_a_los_confirmados(tmp_path):
    exp, r = _arsh_listo(tmp_path)
    exp.resultados_consecuencias[0].rad_5_kw_m2_m = 99  # el .docx quedó con 20
    assert estados(exp, tmp_path / "a", "ARSH", "A")[0]["A03"] == "FALLA"


def test_ppa_pasa_y_falla(tmp_path):
    exp, _ = _arsh_listo(tmp_path)
    (tmp_path / "vacia").mkdir()
    assert estados(exp, tmp_path / "vacia", "PPA", "P")[0]["P01"] == "FALLA"
    generar_ppa(exp, tmp_path / "p")
    e, _ = estados(exp, tmp_path / "p", "PPA", "P")
    assert e["P01"] == "PASA"
    assert not next(x for x in REGISTRO if x.id == "B08").bloqueada
    assert estados(exp, tmp_path / "p", "PPA", "B")[0]["B08"] == "PASA"
    exp.resultados_consecuencias[0].escenario = "HZ-N1-9"  # el PPA no referencia este escenario
    assert estados(exp, tmp_path / "p", "PPA", "B")[0]["B08"] == "FALLA"


def test_marcador_pendiente_de_confirmar():
    """H-A8: el ARSH traduce POR CONFIRMAR a 'PENDIENTE DE CONFIRMAR'; el validador también debe detectarlo."""
    from types import SimpleNamespace
    from omega.validador.marcadores import buscar_marcadores
    doc = SimpleNamespace(relativa="arsh.docx", texto="Fuente: [FUENTE PENDIENTE DE CONFIRMAR]")
    assert [h.marcador for h in buscar_marcadores([doc], [])] == ["PENDIENTE DE CONFIRMAR"]
