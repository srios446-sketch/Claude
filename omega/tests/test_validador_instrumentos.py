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


TEXTO45 = " ".join(f"palabra{i}" for i in range(45))


def completar_mia(r):
    """Simula a la persona que termina la MIA: redacta cajas HITL, portada, resumen y Leopold."""
    from openpyxl import load_workbook
    d = Document(str(r["docx"]))
    for t in d.tables:
        if t.rows[0].cells[0].text.startswith("SECCIÓN HITL"):
            t.rows[0].cells[0].text = TEXTO45
    for p in d.paragraphs:
        if "HITL" in p.text or "Borrador" in p.text:
            p.text = p.text.replace("  [HITL]", "") if p.text.endswith("[HITL]") else "Estado del documento: final"
    d.save(str(r["docx"]))
    res = Document()
    res.add_heading("Resumen ejecutivo", 0)
    res.add_paragraph(TEXTO45)
    res.save(str(r["resumen"]))
    wb = load_workbook(r["leopold"])
    del wb["Instrucciones"]
    for h in ("Magnitud", "Importancia"):
        wb[h]["A2"] = f"Matriz de Leopold - {h}"
        for fila in wb[h].iter_rows(min_row=6, min_col=3):
            fila[0].value = 5
    wb.save(r["leopold"])


def test_mia_pasa_y_falla(tmp_path):
    r = generar_mia(TM._exp(), tmp_path)
    e, rep = estados(TM._exp(), tmp_path, "MIA", "M")
    assert e["M02"] == "FALLA" and e["M06"] == "FALLA" and rep.resultado == "NO_EXPORTAR"  # HITL pendiente, sin versión pública
    assert e["M01"] == e["M04"] == "PASA" and e["M03"] == e["M05"] == e["M07"] == "FALLA"  # resumen, Leopold y secciones sin redactar
    completar_mia(r)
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


def _mia_completa(tmp_path):
    r = generar_mia(TM._exp(), tmp_path)
    completar_mia(r)
    (tmp_path / "MIA_version_publica.docx").write_bytes(r["docx"].read_bytes())
    return r


def test_mia_compuerta_rechaza_vacio_relleno_y_etiquetas(tmp_path):
    r = _mia_completa(tmp_path)
    e, rep = estados(TM._exp(), tmp_path, "MIA", "M")
    assert set(e.values()) == {"PASA"}, e
    # secciones vacías o de relleno
    d = Document(str(r["docx"]))
    cajas = [t for t in d.tables if t.rows[0].cells[0].text.startswith("palabra0")]
    for t in cajas:
        t.rows[0].cells[0].text = "TBD"
    d.save(str(r["docx"]))
    e, rep = estados(TM._exp(), tmp_path, "MIA", "M")
    assert e["M07"] == "FALLA" and rep.resultado == "NO_EXPORTAR"
    for t in cajas:
        t._element.getparent().remove(t._element)
    d.save(str(r["docx"]))
    assert estados(TM._exp(), tmp_path, "MIA", "M")[0]["M07"] == "FALLA"
    # etiquetas [F#], HITL y borrador en documentos de ingreso
    d = Document(str(r["docx"]))
    d.add_paragraph("Fundamento [F4]. Borrador ensamblado; HITL pendiente.")
    d.save(str(r["docx"]))
    rep = estados(TM._exp(), tmp_path, "MIA", "T")[1]
    assert any(h.startswith("T05") for h in rep.motivos) and rep.resultado == "NO_EXPORTAR"


def test_mia_leopold_y_resumen(tmp_path):
    from openpyxl import load_workbook
    r = _mia_completa(tmp_path)
    wb = load_workbook(r["leopold"])
    for h in ("Magnitud", "Importancia"):
        for fila in wb[h].iter_rows(min_row=6, min_col=3):
            fila[0].value = None
    wb.save(r["leopold"])
    e, rep = estados(TM._exp(), tmp_path, "MIA", "M")
    assert e["M05"] == "FALLA" and rep.resultado == "NO_EXPORTAR"
    wb["Magnitud"]["C6"] = 5  # interacción a medias: falta la importancia
    wb.save(r["leopold"])
    assert estados(TM._exp(), tmp_path, "MIA", "M")[0]["M05"] == "FALLA"
    # resumen con las secciones pendientes (o vacío) no pasa
    res = Document()
    res.add_heading("Secciones pendientes de la MIA", 2)
    res.add_paragraph("I.1.1 Proyecto: el responsable técnico por designar (HITL)")
    res.save(str(r["resumen"]))
    assert estados(TM._exp(), tmp_path, "MIA", "M")[0]["M03"] == "FALLA"
    Document().save(str(r["resumen"]))
    assert estados(TM._exp(), tmp_path, "MIA", "M")[0]["M03"] == "FALLA"


def test_mia_generador_sin_etiquetas_f(tmp_path):
    r = generar_mia(TM._exp(), tmp_path)
    from omega.sasisopa.generador import _texto_docx
    assert "[F" not in _texto_docx(r["docx"]).replace("[FALTA", "")


def test_m04_coordenadas_y_datum(tmp_path):
    import re
    from omega.mia.exportar import vertices_geo
    r = generar_mia(TM._exp(), tmp_path)
    m04 = lambda: estados(TM._exp(), tmp_path, "MIA", "M")[0]["M04"]  # noqa: E731
    assert m04() == "PASA"
    kml = r["kml"].read_text(encoding="utf-8")
    r["kml"].write_text(re.sub(r"(-?\d+\.\d+),(\d+\.\d+),0", lambda m: f"{float(m[1]) + 0.001:.8f},{m[2]},0", kml), encoding="utf-8")
    assert m04() == "FALLA"  # KML corrido ~100 m
    r["kml"].write_text(kml, encoding="utf-8")
    d = Document(str(r["docx"]))
    t = next(t for t in d.tables if t.rows[0].cells[-1].text == "Lambert Y (m)")
    t.rows[1].cells[3].text = "1.00"
    d.save(str(r["docx"]))
    assert m04() == "FALLA"  # Lambert del .docx distinto al expediente
    # el datum de poligono_geo se respeta: NAD27 mueve el punto decenas de metros respecto de WGS84
    geo = [{"id": f"V{i}", "lat": la, "lon": lo} for i, (la, lo) in enumerate(vertices_geo(TM._exp())[:-1], 1)]
    e = TM._exp().model_copy(deep=True)
    e.ubicacion.poligono_geo = {"datum": "WGS84", "vertices": geo + geo[:1]}
    a = vertices_geo(e)[0]
    e.ubicacion.poligono_geo = {"datum": "NAD27", "vertices": geo + geo[:1]}
    assert abs(vertices_geo(e)[0][0] - a[0]) > 1e-4


def test_m06_version_publica_con_texto(tmp_path):
    exp, tr = TM._exp(), hacer_tr()
    est = lambda: estados(exp, tmp_path, "MIA", "M")[0]["M06"]  # noqa: E731
    assert est() == "FALLA"
    (tmp_path / "MIA_version_publica.docx").write_bytes(b"")
    assert est() == "FALLA"  # 0 bytes
    d = Document()
    d.save(str(tmp_path / "MIA_version_publica.docx"))
    assert est() == "FALLA"  # sin texto
    d.add_paragraph("Texto de la versión pública")
    d.save(str(tmp_path / "MIA_version_publica.docx"))
    assert est() == "PASA"


def test_m08_mia_regional(tmp_path):
    reg = hacer_tr(modalidad="regional", homoclave="ASEA-00-024")
    def m(carpeta, tr, id_):
        rep = compuerta(TM._exp(), carpeta, "MIA", tr, date(2027, 2, 2))
        return next(x for x in rep.resultados if x.id == id_)
    generar_mia(TM._exp(), tmp_path / "p")
    generar_mia(TM._exp(), tmp_path / "r", modalidad="regional")
    assert m(tmp_path / "p", hacer_tr(), "M08").estado == "PASA"
    assert m(tmp_path / "r", reg, "M08").estado == "PASA" and m(tmp_path / "r", reg, "M01").estado == "PASA"
    for tr in (reg, hacer_tr(modalidad="regional"), hacer_tr(homoclave="ASEA-00-024", modalidad=None)):
        x = m(tmp_path / "p", tr, "M08")  # MIA particular declarada como regional
        assert x.estado == "FALLA" and x.severidad == "P0" and "usa la estructura particular" in x.evidencia
    assert m(tmp_path / "r", hacer_tr(), "M08").estado == "FALLA"  # regional declarada como particular
    assert compuerta(TM._exp(), tmp_path / "p", "MIA", reg, date(2027, 2, 2)).resultado == "NO_EXPORTAR"


def test_a04_radios_centrados_en_el_expediente(tmp_path):
    import re
    exp, r = _arsh_listo(tmp_path)
    a04 = lambda: estados(exp, tmp_path / "a", "ARSH", "A")[0]["A04"]  # noqa: E731
    assert a04() == "PASA"
    kml = r["kml"].read_text(encoding="utf-8")
    r["kml"].write_text(re.sub(r"(-?\d+\.\d+),(\d+\.\d+),0", lambda m: f"{float(m[1]) + 0.01:.8f},{m[2]},0", kml), encoding="utf-8")
    assert a04() == "FALLA"


def test_m06_version_publica_pdf(tmp_path):
    """Un PDF de versión pública sin texto (p. ej. escaneado) falla; con texto pasa."""
    from reportlab.pdfgen import canvas
    exp = TM._exp()
    est = lambda: estados(exp, tmp_path, "MIA", "M")[0]["M06"]  # noqa: E731
    for texto, esperado in ((None, "FALLA"), ("Versión pública testada", "PASA")):
        c = canvas.Canvas(str(tmp_path / "MIA_version_publica.pdf"))
        if texto:
            c.drawString(72, 720, texto)
        c.showPage(); c.save()
        assert est() == esperado
