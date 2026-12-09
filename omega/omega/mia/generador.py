"""Generador de la MIA-P: .docx, matriz de Leopold .xlsx, resumen ejecutivo, SHP/KML y reporte HITL."""
from __future__ import annotations

import json
import math
import re
from datetime import date
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from omega.expediente.modelo import Expediente, Instrumento
from omega.sasisopa.generador import PROHIBIDOS, DatosFaltantes, _texto_docx

from .exportar import exportar_poligono, vertices_geo, vertices_lambert

ETAPAS = ("Preparación del sitio", "Construcción", "Operación", "Abandono del sitio")


MODALIDADES = ("particular", "regional")


def cargar_estructura(modalidad: str = "particular") -> dict:
    if modalidad not in MODALIDADES:
        raise ValueError(f"modalidad desconocida: {modalidad!r} (usa {' o '.join(MODALIDADES)})")
    nombre = "estructura.json" if modalidad == "particular" else f"estructura_{modalidad}.json"
    return json.loads(Path(__file__).with_name(nombre).read_text(encoding="utf-8"))


def _modalidad(exp: Expediente, salida: Path, modalidad: str | None) -> str:
    """Parámetro, o campo del expediente si existe, o tramite.json (modalidad u homoclave) de la salida; si no, particular."""
    from omega.validador.catalogo import modalidad_tramite
    from omega.validador.tramite import cargar_tramite
    return modalidad or getattr(exp, "modalidad", None) or modalidad_tramite(cargar_tramite(salida)) or "particular"


def _sf(texto: str) -> str:
    """Quita las etiquetas internas [F#] de fuentes: no deben llegar a ASEA."""
    return re.sub(r"\s*\[F\d+\]", "", texto)


def cuartillas(texto: str, est: dict | None = None) -> int:
    """Cuartillas estimadas por caracteres con espacios (convención de O.M.E.G.A., no de la guía)."""
    est = est or cargar_estructura()
    return math.ceil(len(texto) / est["caracteres_por_cuartilla"]) if texto.strip() else 0


def validar_resumen(ruta, est: dict | None = None) -> tuple[int, bool]:
    est = est or cargar_estructura()
    n = cuartillas(_texto_docx(Path(ruta)), est)
    return n, n <= est["limite_resumen_cuartillas"]


class _Datos:
    """Valores del expediente; lo que falta se marca y se acumula para el reporte."""

    def __init__(self, exp: Expediente):
        self.exp, self.faltas = exp, []

    def v(self, valor, campo: str) -> str:
        if valor in (None, ""):
            self.faltas.append(campo)
            return f"[FALTA EN EXPEDIENTE: {campo}]"
        return getattr(valor, "value", None) and str(valor.value).replace("_", " ") or str(valor)


def _sombrear(celda, color="FFF2CC"):
    tcPr = celda._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), color)
    tcPr.append(sh)


def _tabla(doc, enc, filas):
    t = doc.add_table(rows=1, cols=len(enc))
    t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, enc):
        c.text = h
        c.paragraphs[0].runs[0].bold = True
    for f in filas:
        for c, x in zip(t.add_row().cells, f):
            c.text = str(x)
    return t


def _hitl(doc, sub, responsable):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    _sombrear(c)
    c.text = f"SECCIÓN HITL: la redacta y firma {responsable}."
    c.paragraphs[0].runs[0].bold = True
    if sub["fuente"] == "expediente":
        extra = f"Complemento del apartado; los datos del expediente están arriba. Falta: {sub['pendiente']}. "
    elif sub["fuente"] == "capa oficial":
        extra = "Requiere cruce con capa oficial (no incorporada por O.M.E.G.A. en este hito) y vinculación. "
    else:
        extra = "Requiere trabajo de campo, vinculación jurídica o juicio experto. "
    if sub.get("aplica_si"):
        extra += f"Aplica solo si {sub['aplica_si']}. "
    c.add_paragraph(f"{extra}Fundamento: {_sf(sub['fundamento'])}. Estado: pendiente.")


def actividades(exp: Expediente) -> list[tuple[str, str]]:
    """Actividades derivadas del expediente: (etapa, actividad). El evaluador las completa (HITL)."""
    so = exp.ubicacion.superficie_obra
    out = [(ETAPAS[0], "Preparación del sitio" + (f" (superficie de obra {so})" if so else ""))]
    out += [(ETAPAS[1], f"Instalación de {e.tipo or 'equipo'} {e.tag}") for e in exp.equipos] or \
           [(ETAPAS[1], "Construcción de obras del proyecto")]
    out += [(ETAPAS[2], f"Almacenamiento y manejo de {s.nombre or s.cas}") for s in exp.sustancias] or \
           [(ETAPAS[2], "Operación de la instalación")]
    out.append((ETAPAS[3], "Abandono del sitio"))
    return out


def _leopold(exp: Expediente, est: dict, ruta: Path) -> Path:
    nombre = exp.proyecto.nombre
    factores = [(g, f) for g, fs in est["factores_ambientales_propuestos"].items() for f in fs]
    acts = actividades(exp)
    wb = Workbook()
    ws = wb.active
    ws.title = "Instrucciones"
    for fila in (["Proyecto", nombre], ["Documento", "Matriz de Leopold (MIA-P, cap. V) - borrador para el evaluador"],
                 ["Qué es", "Actividades del expediente (filas) por factores ambientales propuestos (columnas)."],
                 ["SECCIÓN HITL", "Las celdas de las hojas Magnitud e Importancia están vacías a propósito: "
                  "las llena y firma el evaluador. Los factores son una propuesta editable; la metodología se justifica en V.1."],
                 ["Fundamento", "Guía ASEA MIA-P V.1.1; la matriz no debe tener celdas vacías donde haya interacción antes de ingresar."]):
        ws.append(fila)
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 110
    for hoja in ("Magnitud", "Importancia"):
        w = wb.create_sheet(hoja)
        w["A1"] = nombre
        w["A1"].font = Font(bold=True, size=12)
        w["A2"] = f"Matriz de Leopold - {hoja} (HITL: la llena el evaluador)"
        w.append([])
        w.append(["Etapa", "Actividad"] + [g for g, _ in factores])
        w.append(["", ""] + [f for _, f in factores])
        for c in (*w[4], *w[5]):
            c.font = Font(bold=True)
            c.alignment = Alignment(wrap_text=True, vertical="center")
        for et, ac in acts:
            w.append([et, ac] + [None] * len(factores))
        w.column_dimensions["A"].width = 24
        w.column_dimensions["B"].width = 55
        for i in range(len(factores)):
            w.column_dimensions[w.cell(4, 3 + i).column_letter].width = 18
        for fila in w.iter_rows(min_row=6, min_col=3):
            for c in fila:
                c.fill = PatternFill("solid", fgColor="FFF2CC")
    wb.save(ruta)
    return ruta


def _resumen(exp: Expediente, d: _Datos, hitl: list[dict], ruta: Path) -> Path:
    p, u = exp.proyecto, exp.ubicacion
    doc = Document()
    doc.styles["Normal"].font.size = Pt(11)
    doc.add_heading("Resumen ejecutivo", 0)
    doc.add_heading(d.v(p.nombre, "proyecto.nombre"), 1)
    doc.add_paragraph(f"Promovente: {d.v(p.promovente, 'proyecto.promovente')}. "
                      f"Naturaleza: {d.v(p.tipo_instalacion, 'proyecto.tipo_instalacion')}. "
                      f"Ubicación: {d.v(u.municipio, 'ubicacion.municipio')}, {d.v(u.estado, 'ubicacion.estado')}.")
    doc.add_paragraph(f"Superficie del predio: {d.v(u.superficie_predio, 'ubicacion.superficie_predio')}. "
                      f"Superficie de obra: {d.v(u.superficie_obra, 'ubicacion.superficie_obra')}.")
    doc.add_heading("Sustancias", 2)
    for s in exp.sustancias:
        doc.add_paragraph(f"{s.nombre or s.cas}: inventario máximo {d.v(s.inventario_maximo, 'sustancias.inventario_maximo')}",
                          style="List Bullet")
    doc.add_heading("Secciones pendientes de la MIA", 2)
    doc.add_paragraph("El resumen de estas secciones lo completa quien las redacta (HITL):")
    for h in hitl:
        doc.add_paragraph(f"{h['id']} {h['titulo']}: {h['responsable']}", style="List Bullet")
    doc.save(ruta)
    return ruta


def _portada(doc, exp, d, fecha, modalidad):
    p = exp.proyecto
    doc.add_paragraph("\n\n")
    doc.add_heading("Manifestación de Impacto Ambiental", 0)
    doc.add_paragraph(f"Sector hidrocarburos · Modalidad {modalidad.capitalize()}").runs[0].bold = True
    doc.add_heading(d.v(p.nombre, "proyecto.nombre"), 1)
    for k, v in (("Promovente", d.v(p.promovente, "proyecto.promovente")),
                 ("Responsable técnico", d.v(p.responsable_tecnico.nombre, "proyecto.responsable_tecnico.nombre")),
                 ("Fecha de elaboración", fecha.strftime("%d/%m/%Y")),
                 ("Estado del documento", "Borrador ensamblado por O.M.E.G.A.; las secciones marcadas HITL están pendientes")):
        doc.add_paragraph(f"{k}: {v}")
    doc.add_page_break()


def _bloque(doc, nombre, exp, d, extra):
    p, u = exp.proyecto, exp.ubicacion
    if nombre == "campos":
        filas = []
        for ruta in extra["campos"]:
            obj = exp
            for parte in ruta.split("."):
                obj = getattr(obj, parte, None)
            filas.append((ruta.split(".")[-1].replace("_", " ").capitalize(), d.v(obj, ruta)))
        _tabla(doc, ["Dato", "Valor"], filas)
    elif nombre == "coordenadas_superficies":
        _bloque(doc, "coordenadas", exp, d, extra)
        _bloque(doc, "superficies", exp, d, extra)
    elif nombre == "coordenadas":
        if u.poligono_utm:
            pu = u.poligono_utm
            doc.add_paragraph(f"Coordenadas UTM, zona {pu.zona}{pu.hemisferio}, datum {pu.datum.value}.")
            _tabla(doc, ["Vértice", "Este (m)", "Norte (m)"], [(v.id or i + 1, f"{v.este:.3f}", f"{v.norte:.3f}")
                                                               for i, v in enumerate(pu.vertices)])
        else:
            d.faltas.append("ubicacion.poligono_utm")
            doc.add_paragraph("[FALTA EN EXPEDIENTE: ubicacion.poligono_utm]")
        geo = vertices_geo(exp)
        if geo:
            doc.add_paragraph("Coordenadas geográficas (WGS84; las del expediente se convierten desde su datum) y Lambert "
                              "(Cónica Conforme de Lambert de México, EPSG:6372, que pide la guía).")
            _tabla(doc, ["Vértice", "Latitud", "Longitud", "Lambert X (m)", "Lambert Y (m)"],
                   [(i + 1, f"{la:.6f}", f"{lo:.6f}", f"{x:.2f}", f"{y:.2f}")
                    for i, ((la, lo), (x, y)) in enumerate(zip(geo, vertices_lambert(exp)))])
        else:
            d.faltas.append("ubicacion.poligono_geo")
            doc.add_paragraph("[FALTA EN EXPEDIENTE: ubicacion.poligono_geo]")
    elif nombre == "superficies":
        sp, so = u.superficie_predio, u.superficie_obra
        filas = [("Predio", d.v(sp, "ubicacion.superficie_predio")), ("Obra", d.v(so, "ubicacion.superficie_obra"))]
        if sp and so:
            filas.append(("Obra / predio", f"{so.canonica() / sp.canonica() * 100:.2f} %"))
        _tabla(doc, ["Superficie", "Valor"], filas)
        doc.add_paragraph("Superficies temporales y permanentes con su porcentaje: el expediente no las distingue; "
                          "las declara el proyectista.")
    elif nombre == "etapas":
        f = exp.fechas
        _tabla(doc, ["Etapa", "Fecha de inicio (según expediente)"], [
            (ETAPAS[0], d.v(f.inicio_preparacion and f.inicio_preparacion.strftime("%d/%m/%Y"), "fechas.inicio_preparacion")),
            (ETAPAS[1], d.v(f.inicio_construccion and f.inicio_construccion.strftime("%d/%m/%Y"), "fechas.inicio_construccion")),
            (ETAPAS[2], d.v(f.inicio_operacion and f.inicio_operacion.strftime("%d/%m/%Y"), "fechas.inicio_operacion")),
            (ETAPAS[3], d.v(f.abandono_estimado and f.abandono_estimado.strftime("%d/%m/%Y"), "fechas.abandono_estimado"))])
    elif nombre == "sustancias":
        _tabla(doc, ["Sustancia", "CAS", "Estado físico", "Inventario máximo"],
               [(s.nombre or "", d.v(s.cas, "sustancias.cas"), d.v(s.estado_fisico, f"sustancias[{s.clave()}].estado_fisico"),
                 d.v(s.inventario_maximo, f"sustancias[{s.clave()}].inventario_maximo")) for s in exp.sustancias])
    elif nombre == "equipos":
        _tabla(doc, ["TAG", "Tipo", "Capacidad", "Sustancia"],
               [(e.tag, d.v(e.tipo, f"equipos[{e.tag}].tipo"), d.v(e.capacidad, f"equipos[{e.tag}].capacidad"),
                 d.v(e.sustancia, f"equipos[{e.tag}].sustancia")) for e in exp.equipos])
    elif nombre == "leopold":
        doc.add_paragraph(f"Actividades del expediente: {len(actividades(exp))}. La matriz está en el archivo "
                          f"{extra['leopold'].name} (hojas Magnitud e Importancia). Las celdas de magnitud e importancia "
                          "quedan vacías para el evaluador.")
        _tabla(doc, ["Etapa", "Actividad"], actividades(exp))
        doc.add_paragraph("SECCIÓN HITL: la valoración de la matriz la redacta y firma el responsable técnico.").runs[0].bold = True
    elif nombre == "resumen":
        n, ok = extra["resumen_cuartillas"]
        doc.add_paragraph(f"Resumen ejecutivo en el archivo {extra['resumen'].name}: {n} cuartilla(s) estimadas; "
                          f"límite {extra['limite']} → {'cumple' if ok else 'EXCEDE'}.")
    elif nombre == "cartografia":
        doc.add_paragraph("Polígono del proyecto exportado en " + ", ".join(x.name for x in extra["poligono"].values()) +
                          ". SHP en Cónica Conforme de Lambert (EPSG:6372); KML en WGS84.")


def generar_mia(expediente: Expediente, salida, *, fecha: date | None = None, modalidad: str | None = None) -> dict:
    """Genera la MIA (particular o regional) en `salida`. Falla si falta el nombre del proyecto o hay conflictos sin resolver.

    Devuelve {'docx','leopold','resumen','shp','kml','reporte': Path, 'hitl': [...], 'faltantes': [...],
    'resumen_cuartillas': int, 'resumen_ok': bool}.
    """
    exp = expediente
    err = [f"conflicto sin resolver: {c.id} ({c.campo})" for c in exp.conflictos_pendientes()]
    if not exp.proyecto.nombre:
        err.append("proyecto.nombre")
    if err:
        raise DatosFaltantes(err)
    salida = Path(salida)
    modalidad = _modalidad(exp, salida, modalidad)
    est = cargar_estructura(modalidad)
    fecha = fecha or exp.fechas.elaboracion or date.today()
    salida.mkdir(parents=True, exist_ok=True)
    d = _Datos(exp)
    resp = {k: v.format(rt=d.v(exp.proyecto.responsable_tecnico.nombre, "proyecto.responsable_tecnico.nombre"),
                        rl=d.v(exp.proyecto.representante_legal.nombre, "proyecto.representante_legal.nombre"))
            for k, v in est["responsables"].items()}
    hitl = [{"id": s["id"], "titulo": s["titulo"], "fuente": s["fuente"] + (" + HITL" if s["fuente"] == "expediente" else ""), "responsable": resp[s["responsable"]]}
            for c in est["capitulos"] for s in c["subapartados"] if "responsable" in s]

    slug = re.sub(r"[^\w]+", "_", exp.proyecto.nombre).strip("_")[:50] or "proyecto"
    extra = {"limite": est["limite_resumen_cuartillas"]}
    extra["leopold"] = _leopold(exp, est, salida / f"Matriz_Leopold_{slug}.xlsx")
    extra["resumen"] = _resumen(exp, d, hitl, salida / f"Resumen_ejecutivo_{slug}.docx")
    extra["resumen_cuartillas"] = validar_resumen(extra["resumen"], est)
    poligono = {}
    if vertices_geo(exp):
        poligono = exportar_poligono(exp, salida, f"poligono_{slug}")
    else:
        d.faltas.append("ubicacion.poligono_geo/poligono_utm (no se exportó SHP/KML)")
    extra["poligono"] = poligono

    doc = Document()
    doc.styles["Normal"].font.size = Pt(11)
    doc.core_properties.subject = f"MIA modalidad {modalidad}"  # M08 lee la estructura usada
    _portada(doc, exp, d, fecha, modalidad)
    doc.add_heading("Índice", 1)
    for c in est["capitulos"]:
        doc.add_paragraph(f"Capítulo {c['numero']}. {c['titulo']}").runs[0].bold = True
        for s in c["subapartados"]:
            doc.add_paragraph(f"    {s['id']} {s['titulo']}" + ("  [HITL]" if "responsable" in s else ""))
    doc.add_page_break()
    for c in est["capitulos"]:
        doc.add_heading(f"Capítulo {c['numero']}. {c['titulo']}", 1)
        doc.add_paragraph(f"Fundamento: {_sf(c['fundamento'])}")
        for s in c["subapartados"]:
            doc.add_heading(f"{s['id']} {s['titulo']}", 2)
            if s["fuente"] == "expediente":
                _bloque(doc, s.get("bloque", "campos"), exp, d, {**extra, "campos": s["campos_expediente"]})
            if "responsable" in s:
                _hitl(doc, s, resp[s["responsable"]])
    ruta = salida / f"MIA_{slug}.docx"
    doc.save(ruta)
    malos = [m for m in PROHIBIDOS if m in _texto_docx(ruta)]
    if malos:
        raise DatosFaltantes([f"{ruta.name}: marcador sin llenar {malos}"])

    faltantes = sorted(set(d.faltas) | {f.ruta for f in exp.faltantes(Instrumento.MIA)})
    n, ok = extra["resumen_cuartillas"]
    L = [f"# Reporte HITL · MIA {modalidad} · {exp.proyecto.nombre}", "",
         f"Fecha: {fecha:%d/%m/%Y}. Secciones HITL: {len(hitl)} de {sum(len(c['subapartados']) for c in est['capitulos'])}.", "",
         "| Subapartado | Título | Fuente | Responsable |", "|---|---|---|---|"]
    L += [f"| {h['id']} | {h['titulo']} | {h['fuente']} | {h['responsable']} |" for h in hitl]
    L += ["", "## Validaciones", f"- Resumen ejecutivo: {n} cuartilla(s) estimadas, límite {est['limite_resumen_cuartillas']}: "
          f"{'cumple' if ok else 'EXCEDE'} (1 cuartilla = {est['caracteres_por_cuartilla']} caracteres, convención de O.M.E.G.A.).",
          f"- Matriz de Leopold: {len(actividades(exp))} actividades, celdas de magnitud e importancia vacías (HITL).",
          "- SHP/KML: " + (", ".join(x.name for x in poligono.values()) or "no exportados"),
          "", f"## Datos faltantes en el expediente ({len(faltantes)})"] + [f"- {f}" for f in faltantes]
    reporte = salida / "Reporte_HITL.md"
    reporte.write_text("\n".join(L) + "\n", encoding="utf-8")
    return {"docx": ruta, "leopold": extra["leopold"], "resumen": extra["resumen"], "reporte": reporte,
            "shp": poligono.get("shp"), "kml": poligono.get("kml"), "hitl": hitl, "faltantes": faltantes,
            "resumen_cuartillas": n, "resumen_ok": ok}
