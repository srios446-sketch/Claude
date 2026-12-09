"""Generador de archivos SINTÉTICOS de un proyecto FICTICIO de estación de servicio.

Todos los nombres, RFC, cédulas, coordenadas y permisos son inventados para pruebas.
No corresponden a ningún proyecto, persona ni empresa real.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

from omega.ingesta.coordenadas import utm_a_geo

AVISO = "PROYECTO FICTICIO - DATOS SINTÉTICOS DE PRUEBA - NO CORRESPONDE A NINGÚN PROYECTO REAL"

NOMBRE = "Estación de Servicio Ficticia Prueba Uno"
PROMOVENTE = "Gasolinera Ficticia de Prueba, S.A. de C.V."
RFC = "GFP010101AB1"
REPRESENTANTE = "Persona Ficticia Representante"
RESPONSABLE = "Ing. Persona Ficticia Responsable"
CEDULA = "1234567"
ZONA, DATUM = 14, "WGS84"
# rectángulo de 50 x 40 m = 2,000 m2 (zona 14N, coordenadas inventadas)
VERTICES_UTM = [("V1", 580000.0, 2100000.0), ("V2", 580050.0, 2100000.0),
                ("V3", 580050.0, 2100040.0), ("V4", 580000.0, 2100040.0)]
SUP_PREDIO = "2,000.00 m2"
SUP_OBRA = "1,450.00 m2"
SUSTANCIAS = [("Gasolina", "86290-81-5", "60,000", "Líquido", "0.05", "25"),
              ("Diésel", "68476-34-6", "40,000", "Líquido", "0.05", "25")]
EQUIPOS = [("TQ-01", "Tanque de almacenamiento subterráneo", "60000", "0.35", "0.05", "50", "25", "Gasolina"),
           ("TQ-02", "Tanque de almacenamiento subterráneo", "40000", "0.35", "0.05", "50", "25", "Diésel")]
PERMISO = "PL/00000/EXP/ES/2026-FICTICIO"


def vertices_geo() -> list[tuple[str, float, float]]:
    out = []
    for vid, e, n in VERTICES_UTM:
        lat, lon = utm_a_geo(e, n, ZONA, "N", DATUM)
        out.append((vid, lat, lon))
    return out


def crear_pdf(ruta: Path) -> Path:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib import colors

    st = getSampleStyleSheet()["Normal"]
    grid = TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.black)])
    h = [Paragraph(AVISO, st), Spacer(1, 8), Paragraph("Memoria descriptiva", st), Spacer(1, 8)]
    for linea in [f"Nombre del proyecto: {NOMBRE}", f"Promovente: {PROMOVENTE}", f"RFC: {RFC}",
                  f"Representante legal: {REPRESENTANTE}", f"Responsable técnico: {RESPONSABLE}",
                  f"Cédula profesional: {CEDULA}", "Tipo de instalación: Estación de servicio",
                  "Etapa: operación", "Municipio: Municipio Ficticio", "Entidad federativa: Estado Ficticio",
                  f"Superficie del predio: {SUP_PREDIO}", f"Superficie de obra: {SUP_OBRA}"]:
        h.append(Paragraph(linea, st))
    h += [PageBreak(), Paragraph(f"Cuadro de construcción. Coordenadas UTM Zona {ZONA}Q, datum {DATUM}", st),
          Spacer(1, 6)]
    t = Table([["Vértice", "Este (X)", "Norte (Y)"]] + [[v, f"{e:,.2f}", f"{n:,.2f}"] for v, e, n in VERTICES_UTM])
    t.setStyle(grid)
    h += [t, Spacer(1, 12), Paragraph("Inventario de sustancias", st), Spacer(1, 6)]
    t2 = Table([["Sustancia", "CAS", "Inventario máximo (L)", "Estado físico", "Presión de operación (kg/cm2)",
                 "Temperatura de operación (°C)"]] + [list(s) for s in SUSTANCIAS])
    t2.setStyle(grid)
    h.append(t2)
    SimpleDocTemplate(str(ruta), pagesize=letter).build(h)
    return ruta


def crear_docx(ruta: Path, promovente: str = PROMOVENTE) -> Path:
    import docx

    d = docx.Document()
    d.add_paragraph(AVISO)
    d.add_paragraph("Datos del promovente y del responsable técnico")
    for linea in [f"Nombre del proyecto: {NOMBRE}", f"Razón social: {promovente}", f"RFC: {RFC}",
                  "Domicilio: Calle Ficticia 123, Municipio Ficticio", "Correo electrónico: contacto@ejemplo.invalid",
                  f"Representante legal: {REPRESENTANTE}", "Poder notarial: Escritura 0000 (ficticia)",
                  f"Responsable técnico: {RESPONSABLE}", "RFC del responsable técnico: FIRP800101AB2",
                  f"Cédula profesional: {CEDULA}", f"Permiso CNE: {PERMISO}"]:
        d.add_paragraph(linea)
    d.add_paragraph("Lista de equipos")
    enc = ["TAG", "Tipo", "Capacidad (L)", "P. diseño (kg/cm2)", "P. operación (kg/cm2)", "T. diseño (°C)",
           "T. operación (°C)", "Sustancia"]
    t = d.add_table(rows=1 + len(EQUIPOS), cols=len(enc))
    for j, h in enumerate(enc):
        t.cell(0, j).text = h
    for i, fila in enumerate(EQUIPOS, 1):
        for j, v in enumerate(fila):
            t.cell(i, j).text = v
    d.save(str(ruta))
    return ruta


def crear_xlsx(ruta: Path, inventario_gasolina: float = 60000) -> Path:
    import openpyxl

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Inventario"
    ws.append([AVISO])
    ws.append(["Sustancia", "CAS", "Inventario máximo (L)", "Estado físico"])
    ws.append(["Gasolina", "86290-81-5", inventario_gasolina, "Líquido"])
    ws.append(["Diésel", "68476-34-6", 40000, "Líquido"])
    ws2 = wb.create_sheet("Nodos")
    ws2.append(["Nodo", "Descripción", "Intención de diseño", "DTI", "Equipos"])
    ws2.append(["N-01", "Descarga de autotanque a TQ-01", "Recibir gasolina a presión atmosférica", "DTI-001-FICT", "TQ-01"])
    ws2.append(["N-02", "Descarga de autotanque a TQ-02", "Recibir diésel a presión atmosférica", "DTI-001-FICT", "TQ-02"])
    ws3 = wb.create_sheet("Receptores")
    ws3.append(["Receptor", "Tipo", "Distancia (m)", "Población"])
    ws3.append(["Escuela Primaria Ficticia", "Escuela primaria", 180, 350])
    ws3.append(["Viviendas colindantes ficticias", "Vivienda", 25, 40])
    ws4 = wb.create_sheet("Datos")
    ws4.append(["Inicio de preparación", "2027-01-15"])
    ws4.append(["Inicio de construcción", "2027-03-01"])
    ws4.append(["Inicio de operación", "2027-09-01"])
    ws4.append(["Abandono estimado", "2057-09-01"])
    ws4.append(["Municipio", "Municipio Ficticio"])
    wb.save(str(ruta))
    return ruta


def kml_texto(verts: list[tuple[str, float, float]]) -> str:
    coords = " ".join(f"{lon:.8f},{lat:.8f},0" for _, lat, lon in verts + verts[:1])
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>{AVISO}</name>
<Placemark><name>Predio ficticio</name><Polygon><outerBoundaryIs><LinearRing>
<coordinates>{coords}</coordinates></LinearRing></outerBoundaryIs></Polygon></Placemark>
</Document></kml>"""


def crear_kml(ruta: Path, desplazar_m: float = 0.0) -> Path:
    verts = vertices_geo()
    if desplazar_m:
        verts = [(v, lat + desplazar_m / 111_320, lon) for v, lat, lon in verts]
    ruta.write_text(kml_texto(verts), encoding="utf-8")
    return ruta


def crear_kmz(ruta: Path) -> Path:
    with zipfile.ZipFile(ruta, "w") as z:
        z.writestr("doc.kml", kml_texto(vertices_geo()))
    return ruta


def crear_shp(base: Path) -> Path:
    import shapefile
    from pyproj import CRS

    with shapefile.Writer(str(base), shapeType=shapefile.POLYGON) as w:
        w.field("NOMBRE", "C")
        anillo = [[e, n] for _, e, n in VERTICES_UTM]
        w.poly([anillo[::-1] + [anillo[-1]]])  # sentido horario, como exige el formato
        w.record("PREDIO FICTICIO")
    base.with_suffix(".prj").write_text(CRS.from_epsg(32614).to_wkt("WKT1_ESRI"))
    return base.with_suffix(".shp")


def crear_carpeta(carpeta: Path) -> Path:
    carpeta.mkdir(parents=True, exist_ok=True)
    crear_pdf(carpeta / "memoria_descriptiva_FICTICIA.pdf")
    crear_docx(carpeta / "datos_promovente_FICTICIO.docx")
    crear_xlsx(carpeta / "inventario_FICTICIO.xlsx")
    crear_kml(carpeta / "poligono_FICTICIO.kml")
    (carpeta / "LEEME_FICTICIO.txt").write_text(AVISO + "\n", encoding="utf-8")
    return carpeta
