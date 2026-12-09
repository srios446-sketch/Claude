"""ARSH/ERA (Guía ARSH 2020, apartados 5.1-5.10) y PPA en .docx + Reporte_HITL.md. Sin HITL 3 no se genera nada."""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from docx import Document
from docx.shared import Pt

from omega.consecuencias.escenarios import METEO
from omega.expediente.modelo import Expediente
from omega.mia.generador import _hitl as _hitl_mia, _tabla
from omega.sasisopa.generador import PROHIBIDOS, DatosFaltantes, _texto_docx

from . import hazop as H, radios as R

_HITL = {"fuente": "HITL", "fundamento": "Guía ARSH 2020 (apartado indicado)"}
CAPITULOS = [  # (cap., apartado guía, título)
    (1, "5.1", "Descripción del proyecto"), (2, "5.2", "Descripción del proceso"), (3, "5.3", "Descripción del entorno"),
    (4, "5.4", "Análisis y evaluación de riesgos"), (5, "5.5", "Planos de radios potenciales de afectación"),
    (6, "5.6", "Vulnerabilidad e interacciones de riesgo"), (7, "5.7", "Reposicionamiento de escenarios"),
    (8, "5.8", "Sistemas de seguridad y medidas"), (9, "5.9", "Conclusiones"), (10, "5.10", "Resumen ejecutivo")]
PPA_SECCIONES = ["Datos generales", "Escenarios de riesgo y radios", "Medidas preventivas", "Brigadas de emergencia",
                 "Directorio de emergencia", "Capacitación y simulacros", "Mantenimiento e integridad mecánica", "Firmas"]


def _v(valor, campo, faltas):
    if valor in (None, ""):
        faltas.append(campo)
        return f"[FALTA EN EXPEDIENTE: {campo}]"
    return str(getattr(valor, "value", valor))


def _hitl(doc, ap, responsable, hitl, nota=""):
    sub = {**_HITL, "fundamento": f"Guía ARSH 2020, {ap}"}
    _hitl_mia(doc, sub, responsable)
    if nota:
        doc.add_paragraph(nota)
    hitl.append(ap)


def _preparar(exp: Expediente, salida) -> tuple[Path, list[dict]]:
    err = [f"conflicto sin resolver: {c.id} ({c.campo})" for c in exp.conflictos_pendientes()]
    if not exp.proyecto.nombre:
        err.append("proyecto.nombre")
    if err:
        raise DatosFaltantes(err)
    rs = R.radios(exp)  # falla sin HITL 3
    salida = Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    return salida, rs


def _tabla_radios(doc, rs):
    _tabla(doc, ["Escenario", "Zona", "Radio (m)", "Criterio (Tabla 31)"],
           [(r["escenario"], r["zona"].replace("_", " "), f"{r['radio_m']:.1f}", r["criterio"]) for r in rs])


def _tabla_hazop(doc, exp, esc):
    _tabla(doc, ["Nodo", "Desviación", "Causa", "Consecuencia", "Salvaguardas", "F", "S", "Riesgo", "Recomendación"],
           [(f.nodo, f.desviacion, f.causa, f.consecuencia, f.salvaguardas or "", f.frecuencia, f.severidad,
             H.nivel(f.frecuencia, f.severidad, esc), f.recomendacion or "") for f in exp.hazop])


def _cerrar(doc, ruta, titulo, exp, fecha, hitl, faltas, extra, salida):
    doc.save(ruta)
    malos = [m for m in PROHIBIDOS if m in _texto_docx(ruta)]
    if malos:
        raise DatosFaltantes([f"{ruta.name}: marcador sin llenar {malos}"])
    L = [f"# Reporte HITL · {titulo} · {exp.proyecto.nombre}", "", f"Fecha: {fecha:%d/%m/%Y}. Secciones HITL: {len(hitl)}.", ""]
    L += [f"- {h}" for h in hitl]
    if titulo == "ARSH" and any(f.origen == "BORRADOR IA" for f in exp.hazop):
        L += ["", "## HAZOP: borrador de IA", "- Las filas con origen BORRADOR IA las propuso Claude; no sustituyen la sesión del "
              "equipo multidisciplinario, que las revisa, corrige y firma (HITL 2)."]
    L += ["", "## POR CONFIRMAR"] + [f"- {x}" for x in extra]
    L += ["", f"## Datos faltantes en el expediente ({len(set(faltas))})"] + [f"- {f}" for f in sorted(set(faltas))]
    rep = salida / f"Reporte_HITL_{titulo.split()[0]}.md"
    rep.write_text("\n".join(L) + "\n", encoding="utf-8")
    return rep


def generar_arsh(expediente: Expediente, salida, *, fecha: date | None = None, escalas: dict | None = None) -> dict:
    exp = expediente
    salida, rs = _preparar(exp, salida)
    esc = escalas or H.escalas()
    fecha = fecha or exp.fechas.elaboracion or date.today()
    slug = re.sub(r"[^\w]+", "_", exp.proyecto.nombre).strip("_")[:50] or "proyecto"
    mapas = R.exportar(exp, salida, f"radios_{slug}")
    inter = R.interacciones(exp)
    faltas, hitl = [], []
    p, u = exp.proyecto, exp.ubicacion
    doc = Document()
    doc.styles["Normal"].font.size = Pt(11)
    doc.add_heading(f"Análisis de Riesgo del Sector Hidrocarburos (ARSH/ERA) · {p.nombre}", 0)
    doc.add_paragraph(f"Promovente: {_v(p.promovente, 'proyecto.promovente', faltas)} · Fecha: {fecha:%d/%m/%Y}")
    doc.add_paragraph("Borrador ensamblado por O.M.E.G.A.; las secciones marcadas HITL están pendientes de una persona.")
    for n, ap, tit in CAPITULOS:
        doc.add_heading(f"Capítulo {n}. {ap} {tit}", 1)
        if n == 1:
            doc.add_paragraph(f"Proyecto: {p.nombre}. Etapa: {_v(p.etapa, 'proyecto.etapa', faltas)}. "
                              f"Tipo de instalación: {_v(p.tipo_instalacion, 'proyecto.tipo_instalacion', faltas)}.")
            doc.add_paragraph(f"Ubicación: {_v(u.direccion, 'ubicacion.direccion', faltas)}, "
                              f"{_v(u.municipio, 'ubicacion.municipio', faltas)}, {_v(u.estado, 'ubicacion.estado', faltas)}.")
            doc.add_paragraph(f"Responsable técnico: {_v(p.responsable_tecnico.nombre, 'proyecto.responsable_tecnico.nombre', faltas)}.")
        elif n == 2:
            _tabla(doc, ["Sustancia", "CAS", "Inventario máx.", "Estado"],
                   [(s.nombre, s.cas, s.inventario_maximo or "", s.estado_fisico.value if s.estado_fisico else "") for s in exp.sustancias])
            _tabla(doc, ["TAG", "Tipo", "Sustancia"], [(e.tag, e.tipo or "", e.sustancia or "") for e in exp.equipos])
            _tabla(doc, ["Nodo", "Descripción", "DTI"], [(x.id, x.descripcion or "", x.dti or "") for x in exp.nodos])
        elif n == 3:
            doc.add_paragraph(f"Meteorología para el modelado (Guía ARSH 5.4.2.2): viento {METEO['viento_m_s']} m/s, estabilidad "
                              f"{METEO['estabilidad_dia']} (día) y {METEO['estabilidad_noche']} (noche).")
            _hitl(doc, ap, "el responsable técnico", hitl, "Serie meteorológica de 10 años y fenómenos naturales (atlas de riesgo).")
        elif n == 4:
            doc.add_heading("5.4.1 Identificación y jerarquización (HAZOP)", 2)
            _tabla_hazop(doc, exp, esc)
            doc.add_paragraph("Escalas y matriz de riesgo: omega/arsh/escalas.json y hoja Matriz de la plantilla "
                              "(pendiente de confirmar por el regulado, Guía ARSH 5.4.1.4).")
            doc.add_heading("5.4.2 Frecuencias y consecuencias", 2)
            _tabla(doc, ["Escenario", "Tipo", "TAG", "Sustancia"], [(e.id, e.tipo, e.tag, e.sustancia) for e in exp.escenarios])
            _tabla_radios(doc, rs)
            _hitl(doc, ap, "el equipo multidisciplinario", hitl, "Análisis preliminar (5.4.1.1), antecedentes (5.4.1.2) y frecuencias (5.4.2.1).")
        elif n == 5:
            _tabla_radios(doc, rs)
            doc.add_paragraph(f"Archivos: {mapas['kml'].name} (WGS84) y {mapas['shp'].name} (EPSG:6372). "
                              "Los radios se centran en el centroide del polígono del proyecto.")
            _hitl(doc, ap, "quien elabora, revisa y autoriza", hitl, "Plano a escala 1:50,000 a 1:500, doble carta, con las firmas:")
            _tabla(doc, ["Función", "Nombre", "Firma"], [("Elabora", "", ""), ("Revisa", "", ""), ("Autoriza", "", "")])
        elif n == 6:
            if inter is None:
                _hitl(doc, ap, "el responsable técnico", hitl, "El expediente no trae receptores: la tabla de interacciones queda pendiente.")
            else:
                _tabla(doc, ["Escenario", "Zona", "Radio (m)", "Receptor", "Tipo", "Distancia (m)", "Dentro"],
                       [(i["escenario"], i["zona"], f"{i['radio_m']:.1f}", i["receptor"], i["tipo"],
                         "" if i["distancia_m"] is None else f"{i['distancia_m']:.1f}", i["dentro"]) for i in inter])
                if any(i["dentro"] == "SIN UBICACION" for i in inter):
                    _hitl(doc, ap, "el responsable técnico", hitl, "Hay receptores sin ubicación ni distancia.")
            _hitl(doc, ap, "el equipo multidisciplinario", hitl, "Efecto dominó entre equipos propios y ajenos.")
        elif n == 8:
            recs = [(f.nodo, f.desviacion, f.salvaguardas or "", f.recomendacion or "") for f in exp.hazop if f.recomendacion]
            _tabla(doc, ["Nodo", "Desviación", "Salvaguardas", "Recomendación"], recs)
            _hitl(doc, ap, "el equipo multidisciplinario", hitl, "Sistemas de seguridad verificados en DTI.")
        else:
            _hitl(doc, ap, "el responsable técnico", hitl,
                  "Se redacta tras el reposicionamiento (ningún escenario en región A residual)." if n == 7 else "")
    ruta = salida / f"ARSH_{slug}.docx"
    extra = ["Escalas de frecuencia/severidad y regiones de la matriz (omega/arsh/escalas.json).",
             "Centro de los radios: el modelo no trae coordenada por equipo; se usó el centroide del polígono."]
    rep = _cerrar(doc, ruta, "ARSH", exp, fecha, hitl, faltas, extra, salida)
    return {"docx": ruta, "reporte": rep, "kml": mapas["kml"], "shp": mapas["shp"], "hitl": hitl,
            "radios": rs, "interacciones": inter, "faltantes": sorted(set(faltas))}


def generar_ppa(expediente: Expediente, salida, *, fecha: date | None = None, escalas: dict | None = None) -> dict:
    exp = expediente
    salida, rs = _preparar(exp, salida)
    esc = escalas or H.escalas()
    fecha = fecha or exp.fechas.elaboracion or date.today()
    slug = re.sub(r"[^\w]+", "_", exp.proyecto.nombre).strip("_")[:50] or "proyecto"
    faltas, hitl = [], []
    p = exp.proyecto
    doc = Document()
    doc.styles["Normal"].font.size = Pt(11)
    doc.add_heading(f"Programa para la Prevención de Accidentes (PPA) · {p.nombre}", 0)
    doc.add_paragraph(f"Promovente: {_v(p.promovente, 'proyecto.promovente', faltas)} · Fecha: {fecha:%d/%m/%Y}")
    for i, tit in enumerate(PPA_SECCIONES, start=1):
        doc.add_heading(f"{i}. {tit}", 1)
        if i == 1:
            doc.add_paragraph(f"RFC: {_v(p.rfc, 'proyecto.rfc', faltas)}. Representante legal: "
                              f"{_v(p.representante_legal.nombre, 'proyecto.representante_legal.nombre', faltas)}. "
                              f"Domicilio: {_v(p.domicilio, 'proyecto.domicilio', faltas)}.")
        elif i == 2:
            _tabla_radios(doc, rs)
        elif i == 3:
            _tabla(doc, ["Nodo", "Desviación", "Salvaguardas", "Recomendación"],
                   [(f.nodo, f.desviacion, f.salvaguardas or "", f.recomendacion or "") for f in exp.hazop])
        elif i in (4, 5):  # el expediente no tiene brigadas ni directorio de emergencia
            faltas.append("brigadas" if i == 4 else "directorio_emergencia")
            doc.add_paragraph(f"[FALTA EN EXPEDIENTE: {'brigadas' if i == 4 else 'directorio de emergencia'}]")
            _hitl(doc, f"PPA {i}", "el responsable técnico", hitl)
        elif i == 8:
            _tabla(doc, ["Función", "Nombre", "Firma"], [("Elabora", "", ""), ("Revisa", "", ""), ("Autoriza", "", "")])
        else:
            _hitl(doc, f"PPA {i}", "el responsable técnico", hitl)
    ruta = salida / f"PPA_{slug}.docx"
    extra = ["Estructura de secciones: la Guía PPA 011 de ASEA (ASEA-00-030) no está en el repositorio; contrastar numerales 4.1-4.5.",
             "Plazo de resolución del ASEA-00-030."]
    rep = _cerrar(doc, ruta, "PPA", exp, fecha, hitl, faltas, extra, salida)
    return {"docx": ruta, "reporte": rep, "hitl": hitl, "radios": rs, "faltantes": sorted(set(faltas))}
