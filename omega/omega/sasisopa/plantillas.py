"""Plantillas .docx creadas con python-docx; contienen etiquetas Jinja que llena docxtpl."""
from __future__ import annotations

from io import BytesIO

from docx import Document
from docx.shared import Pt

PENDIENTE = "Pendiente HITL 4"
REVISION = ("Sección a revisar por el responsable (HITL 4): el contenido técnico de este elemento "
            "no está desarrollado en la base normativa de O.M.E.G.A.; no se inventan requisitos.")


def _tabla_filas(doc, encabezados, fila_jinja, cond=None):
    t = doc.add_table(rows=1, cols=len(encabezados))
    t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, encabezados):
        c.text = h
        for r in c.paragraphs[0].runs:
            r.bold = True
    return t


def _filas_for(t, var, item, campos):
    """Agrega filas {%tr for %} / datos / {%tr endfor %} (sintaxis de docxtpl)."""
    n = len(t.rows[0].cells)
    a = t.add_row().cells
    a[0].text = "{%tr for " + item + " in " + var + " %}"
    b = t.add_row().cells
    for c, campo in zip(b, campos):
        c.text = "{{ " + item + "." + campo + " }}"
    z = t.add_row().cells
    z[0].text = "{%tr endfor %}"


def _encabezado(doc):
    sec = doc.sections[0]
    t = sec.header.add_table(rows=1, cols=2, width=sec.page_width - sec.left_margin - sec.right_margin)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "{{ reg.promovente }}\nRFC {{ reg.rfc }}\n{{ reg.domicilio }}"
    t.rows[0].cells[1].text = "SASISOPA · {{ reg.instalacion }}\n{{ doc.codigo }} · v{{ doc.version }}"
    sec.footer.paragraphs[0].text = "{{ doc.codigo }} · {{ doc.titulo }} · {{ reg.fecha }} · Documento controlado"


def _firmas_y_versiones(doc):
    doc.add_heading("Control de versiones", 2)
    t = _tabla_filas(doc, ["Versión", "Fecha", "Descripción del cambio", "Elaboró"], None)
    r = t.add_row().cells
    r[0].text, r[1].text = "{{ doc.version }}", "{{ reg.fecha }}"
    r[2].text, r[3].text = "Emisión inicial", "{{ reg.responsable_tecnico }}"
    doc.add_heading("Firmas", 2)
    t = _tabla_filas(doc, ["Función", "Nombre", "Firma", "Fecha"], None)
    for f, n in (("Elaboró (responsable técnico)", "{{ reg.responsable_tecnico }}"),
                 ("Revisó (responsable técnico, cédula {{ reg.cedula }})", "{{ reg.responsable_tecnico }}"),
                 ("Aprobó (alta dirección / representante legal)", "{{ reg.representante_legal }}")):
        r = t.add_row().cells
        r[0].text, r[1].text = f, n


def _bloque(doc, nombre):
    if nombre == "sustancias":
        doc.add_heading("Sustancias manejadas en la instalación", 2)
        t = _tabla_filas(doc, ["Sustancia", "CAS", "Estado físico", "Inventario máximo", "HDS"], None)
        _filas_for(t, "sustancias", "s", ["nombre", "cas", "estado", "inventario", "hds"])
    elif nombre == "equipos":
        doc.add_heading("Equipos de la instalación", 2)
        t = _tabla_filas(doc, ["TAG", "Tipo", "Capacidad", "Sustancia"], None)
        _filas_for(t, "equipos", "e", ["tag", "tipo", "capacidad", "sustancia"])
    elif nombre == "riesgos":
        doc.add_heading("Puntos de riesgo derivados del expediente", 2)
        doc.add_paragraph("Cruce de equipos y sustancias del expediente; el análisis de peligros y consecuencias "
                          "se toma del ARSH de esta instalación.")
        t = _tabla_filas(doc, ["Equipo (TAG)", "Sustancia", "Inventario máximo de la sustancia"], None)
        _filas_for(t, "riesgos", "r", ["tag", "sustancia", "inventario"])
    elif nombre == "receptores":
        doc.add_heading("Receptores del entorno", 2)
        doc.add_paragraph("{% if receptores %}Receptores registrados en el expediente:{% else %}"
                          "El expediente no registra receptores cercanos.{% endif %}")
        t = _tabla_filas(doc, ["Receptor", "Tipo", "Distancia (m)"], None)
        _filas_for(t, "receptores", "x", ["nombre", "tipo", "distancia"])
    elif nombre == "permisos":
        doc.add_heading("Permisos de la instalación", 2)
        t = _tabla_filas(doc, ["Número", "Autoridad", "Actividad", "Vigencia"], None)
        _filas_for(t, "permisos", "p", ["numero", "autoridad", "actividad", "vigencia"])
    elif nombre == "responsables":
        doc.add_heading("Responsables y organigrama", 2)
        t = _tabla_filas(doc, ["Puesto", "Nombre", "Reporta a"], None)
        _filas_for(t, "organigrama", "o", ["puesto", "nombre", "reporta_a"])


def construir_plantilla(el: dict, d: dict) -> BytesIO:
    """el: elemento del catálogo (o None para manual); d: documento del catálogo."""
    doc = Document()
    doc.styles["Normal"].font.size = Pt(10)
    _encabezado(doc)
    doc.add_heading("{{ doc.titulo }}", 1)
    if d["tipo"] == "politica":
        doc.add_paragraph("{{ reg.promovente }}, titular de la instalación «{{ reg.instalacion }}» "
                          "({{ reg.tipo }}) ubicada en {{ reg.ubicacion }}, establece este documento como parte de su "
                          "Sistema de Administración de Seguridad Industrial, Seguridad Operativa y Protección al "
                          "Medio Ambiente, que comprende los 18 elementos del art. 13 de la Ley ASEA "
                          "({{ reg.regimen_texto }}).")
        doc.add_heading("Compromisos de la alta dirección", 2)
        doc.add_paragraph(REVISION)
        doc.add_paragraph("Firma de la alta dirección: {{ reg.representante_legal }}, {{ reg.cargo_rep }}.")
    elif d["tipo"] == "manual":
        doc.add_heading("1. Datos del regulado e instalación", 2)
        doc.add_paragraph("Regulado: {{ reg.promovente }} (RFC {{ reg.rfc }}). Instalación: {{ reg.instalacion }}, "
                          "{{ reg.tipo }}, etapa {{ reg.etapa }}. Domicilio: {{ reg.ubicacion }}. "
                          "Régimen aplicable: {{ reg.regimen_texto }}.")
        doc.add_heading("2. Elementos del sistema y documentos que los desarrollan", 2)
        t = _tabla_filas(doc, ["Elemento", "Documento", "Fundamento"], None)
        _filas_for(t, "matriz", "m", ["elemento", "documento", "fundamento"])
        for b in ("responsables", "sustancias", "equipos", "permisos"):
            _bloque(doc, b)
        doc.add_heading("3. Contenido del manual", 2)
        doc.add_paragraph(REVISION)
    elif d["tipo"] == "programa":
        doc.add_paragraph("Programa de Implementación del Sistema de Administración de {{ reg.promovente }} para la "
                          "instalación «{{ reg.instalacion }}», conforme a {{ reg.regimen_texto }}. "
                          "Fecha de elaboración: {{ reg.fecha }}. {{ pi_plazo }}")
        doc.add_heading("Actividades, responsables y tiempos", 2)
        t = _tabla_filas(doc, ["Referencia DACG", "Actividad o resultado", "Responsable", "Fecha de inicio",
                               "Fecha de término", "Evidencia documental"], None)
        _filas_for(t, "pi", "p", ["ref", "actividad", "responsable", "inicio", "termino", "evidencia"])
        doc.add_paragraph("Firma del representante legal: {{ reg.representante_legal }}, {{ reg.cargo_rep }}.")
    else:
        doc.add_heading("Elemento {{ el.numero }} ({{ el.fraccion }}): {{ el.nombre }}", 2)
        doc.add_heading("1. Fundamento", 2)
        doc.add_paragraph("{{ el.fundamento }}")
        doc.add_heading("2. Alcance en esta instalación", 2)
        doc.add_paragraph("Aplica a {{ reg.instalacion }} ({{ reg.tipo }}), {{ reg.ubicacion }}, operada por "
                          "{{ reg.promovente }}.")
        for b in el["bloques"]:
            _bloque(doc, b)
        doc.add_heading("3. Evidencia mínima esperada", 2)
        doc.add_paragraph("{{ el.evidencia }}")
        doc.add_heading("4. Desarrollo técnico", 2)
        doc.add_paragraph(REVISION)
        if d["tipo"] == "formato":
            doc.add_heading("5. Registro", 2)
            t = _tabla_filas(doc, ["Fecha", "Responsable", "Descripción / resultado", "Firma"], None)
            for _ in range(3):
                t.add_row()
    _firmas_y_versiones(doc)
    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf
