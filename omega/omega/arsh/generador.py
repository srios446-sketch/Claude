"""ARSH/ERA (Guía ARSH 2020, apartados 5.1-5.10) y PPA en .docx + Reporte_HITL.md. Sin HITL 3 no se genera nada."""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from docx import Document
from docx.shared import Pt

from omega.consecuencias.escenarios import METEO
from omega.expediente.modelo import Actividad, Expediente, TipoInstalacion
from omega.mia.generador import _hitl as _hitl_mia, _tabla
from omega.sasisopa.generador import PROHIBIDOS, DatosFaltantes, _texto_docx

from omega.mia.exportar import vertices_geo

from . import hazop as H, radios as R

_HITL = {"fuente": "HITL", "fundamento": "Guía ARSH 2020 (apartado indicado)"}
CAPITULOS = [  # (cap., apartado guía, título)
    (1, "5.1", "Descripción del proyecto"), (2, "5.2", "Descripción del proceso"), (3, "5.3", "Descripción del entorno"),
    (4, "5.4", "Análisis y evaluación de riesgos"), (5, "5.5", "Representación en planos de los radios potenciales de afectación"),
    (6, "5.6", "Análisis de vulnerabilidad e interacciones de riesgo"), (7, "5.7", "Reposicionamiento de escenarios"),
    (8, "5.8", "Sistemas de seguridad y medidas para administrar los escenarios de riesgo"), (9, "5.9", "Conclusiones"), (10, "5.10", "Resumen ejecutivo")]


def _t(x) -> str:
    """El .docx no admite la marca interna 'POR CONFIRMAR' (PROHIBIDOS); va al Reporte_HITL."""
    return str(x).replace("POR CONFIRMAR", "PENDIENTE DE CONFIRMAR")


def _fuente(esc, clave) -> str:
    return "[FUENTE PENDIENTE DE CONFIRMAR]" if clave in H.pendiente(esc) else esc["fuentes"][clave]


_celda = lambda valor, campo, faltas: _v(valor, campo, faltas)  # noqa: E731


def _vertices(exp):
    return [(f"V{i}", f"{a:.6f}", f"{o:.6f}") for i, (a, o) in enumerate(vertices_geo(exp)[:-1] or vertices_geo(exp), 1)]


def _tablas_27_28(doc, esc):
    doc.add_heading("Tabla 27. Frecuencia", 3)
    _tabla(doc, ["Nivel", "Descripción y rango", "Fuente"],
           [(i, _t(t), _fuente(esc, "frecuencia")) for i, t in esc["frecuencia"].items()])
    doc.add_heading("Tabla 28. Consecuencia (severidad) por receptor", 3)
    _tabla(doc, ["Receptor", "Nivel", "Descripción", "Fuente"],
           [(d["etiqueta"], i, _t(t), _fuente(esc, rec)) for rec, d in esc["severidad"].items() for i, t in d["niveles"].items()])


def _matrices_y_tabla_29(doc, exp, esc):
    """Matriz por receptor (celda: región y escenarios) y Tabla 29 ordenada de mayor a menor riesgo."""
    nf = len(esc["frecuencia"])
    for rec, d in esc["severidad"].items():
        doc.add_heading(f"Matriz de riesgo: {d['etiqueta']}", 3)
        ns = len(d["niveles"])
        filas = []
        for f in range(nf, 0, -1):
            fila = [f"F{f}"]
            for sv in range(1, ns + 1):
                ids = [f"{x.nodo}-{i}" for i, x in enumerate(exp.hazop, 1) if (x.receptor, x.frecuencia, x.severidad) == (rec, f, sv)]
                fila.append(esc["regiones"][H.nivel(f, sv, esc)][0] + (": " + ", ".join(ids) if ids else ""))
            filas.append(fila)
        _tabla(doc, ["Frecuencia \\ Severidad"] + [f"S{k}" for k in range(1, ns + 1)], filas)
    doc.add_heading("Tabla 29. Escenarios de mayor a menor riesgo", 3)
    orden = sorted(enumerate(exp.hazop, 1), key=lambda t: -t[1].frecuencia * t[1].severidad)
    _tabla(doc, ["Escenario", "Receptor", "Frecuencia", "Severidad", "Riesgo", "Región"],
           [(f"{x.nodo}-{i} {x.desviacion}", esc["severidad"][x.receptor]["etiqueta"] if x.receptor in esc["severidad"] else "",
             x.frecuencia, x.severidad, x.frecuencia * x.severidad, esc["regiones"][H.nivel(x.frecuencia, x.severidad, esc)])
            for i, x in orden])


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


def _ducto(doc, exp, faltas, hitl):
    """Guía ARSH 5.1.2 (Tablas 3, 8, 12). Lo que el expediente no trae va como faltante o HITL; nada se inventa."""
    d = exp.ducto
    doc.add_heading("5.1.2 Transporte por ductos", 2)
    if d is None:
        faltas.append("ducto (Guía ARSH 5.1.2): nombre, longitud, diámetro, espesor, presiones, trazo, válvulas, cruces y derecho de vía")
        doc.add_paragraph("[FALTA EN EXPEDIENTE: ducto]")
    else:
        n = f"ducto.{d.nombre}"
        doc.add_paragraph(f"Ducto {d.nombre}: sustancia {_v(d.sustancia, n + '.sustancia', faltas)}, de {_v(d.origen, n + '.origen', faltas)} "
                          f"a {_v(d.destino, n + '.destino', faltas)}. Recubrimiento anticorrosivo: {_v(d.recubrimiento, n + '.recubrimiento', faltas)}. "
                          f"Derecho de vía: {_v(d.derecho_via_ancho_m, n + '.derecho_via_ancho_m', faltas)} m.")
        doc.add_heading("Tabla 3. Especificaciones de ducto", 3)
        _tabla(doc, ["Nombre", "Origen (km)", "Destino (km)", "Espesor (in)", "Diámetro (in)", "P diseño", "P operación"],
               [(d.nombre, "0+000", _v(d.longitud_km, n + ".longitud_km", faltas), _v(d.espesor_in, n + ".espesor_in", faltas),
                 _v(d.diametro_in, n + ".diametro_in", faltas), _v(d.presion_diseno, n + ".presion_diseno", faltas),
                 _v(d.presion_operacion, n + ".presion_operacion", faltas))])
        doc.add_paragraph(f"Trazo: {len(d.trazo)} vértices (WGS84)." if d.trazo else "[FALTA EN EXPEDIENTE: ducto.trazo]")
        if not d.trazo:
            faltas.append(n + ".trazo")
        doc.add_heading("Tabla 12. Válvulas de seccionamiento", 3)
        if d.valvulas:
            _tabla(doc, ["Nombre", "Ubicación (km)", "Sistema de control"],
                   [(v.nombre, f"{v.km:.3f}", _v(v.control, f"{n}.valvulas[{v.nombre}].control", faltas)) for v in d.valvulas])
        else:
            faltas.append(n + ".valvulas")
            doc.add_paragraph("[FALTA EN EXPEDIENTE: válvulas de seccionamiento]")
        doc.add_heading("Tabla 8. Cruzamientos", 3)
        if d.cruces:
            _tabla(doc, ["Nombre", "Tipo", "Profundidad (m)", "Protección", "Km inicio", "Km fin"],
                   [(c.nombre, _v(c.tipo, f"{n}.cruces[{c.nombre}].tipo", faltas), _v(c.profundidad_m, f"{n}.cruces[{c.nombre}].profundidad_m", faltas),
                     _v(c.proteccion, f"{n}.cruces[{c.nombre}].proteccion", faltas), f"{c.km_inicio:.3f}", f"{c.km_fin:.3f}") for c in d.cruces])
        else:
            faltas.append(n + ".cruces")
            doc.add_paragraph("[FALTA EN EXPEDIENTE: cruzamientos]")
    _hitl(doc, "5.1.2", "el proyectista", hitl,
          "Municipios y entidades que cruza, derivaciones e interconexiones (km y coordenadas), límites de tolerancia a la corrosión, "
          "zonas susceptibles a sismos, deslizamientos e inundaciones, clase de localización (Tabla 4), protección catódica (Tablas 5-7), "
          "señalamientos (Tabla 9), instalaciones superficiales (Tablas 10-12), antigüedad y vida útil remanente (ductos en operación), "
          "planos de trazo y perfil 1:50,000 a 1:500, PND e hidrostáticas, detección de fugas, perfil hidráulico e inspección en línea.")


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
    _tabla(doc, ["Nodo", "Desviación", "Causa", "Consecuencia", "Salvaguardas", "Receptor", "F", "S", "Riesgo", "Recomendación"],
           [(f.nodo, f.desviacion, f.causa, f.consecuencia, f.salvaguardas or "", f.receptor or "", f.frecuencia, f.severidad,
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
            doc.add_paragraph(f"Fecha de inicio de operación: {_v(exp.fechas.inicio_operacion, 'fechas.inicio_operacion', faltas)}. "
                              f"Responsable técnico: {_v(p.responsable_tecnico.nombre, 'proyecto.responsable_tecnico.nombre', faltas)}.")
            doc.add_paragraph("Coordenadas geográficas del polígono (WGS84):")
            if vertices_geo(exp):
                _tabla(doc, ["Vértice", "Latitud", "Longitud"], _vertices(exp))
            else:
                faltas.append("ubicacion.poligono_geo/poligono_utm")
                doc.add_paragraph("[FALTA EN EXPEDIENTE: ubicacion.poligono_geo/poligono_utm]")
            doc.add_heading("Tabla 1. Equipos de proceso", 3)
            _tabla(doc, ["TAG", "Tipo", "Capacidad", "Sustancia", "Códigos, materiales y presión de prueba"],
                   [(e.tag, _celda(e.tipo, f"equipos[{e.tag}].tipo", faltas), _celda(e.capacidad, f"equipos[{e.tag}].capacidad", faltas),
                     _celda(e.sustancia, f"equipos[{e.tag}].sustancia", faltas), "[FALTA EN EXPEDIENTE: códigos, materiales y presión de prueba]")
                    for e in exp.equipos])
            faltas.append("equipos: códigos de diseño, materiales y presión de prueba (Tabla 1)")
            doc.add_heading("Tabla 2. Condiciones de operación y diseño", 3)
            _tabla(doc, ["TAG", "P diseño", "P operación", "T diseño", "T operación"],
                   [(e.tag, _celda(e.presion_diseno, f"equipos[{e.tag}].presion_diseno", faltas),
                     _celda(e.presion_operacion, f"equipos[{e.tag}].presion_operacion", faltas),
                     _celda(e.temperatura_diseno, f"equipos[{e.tag}].temperatura_diseno", faltas),
                     _celda(e.temperatura_operacion, f"equipos[{e.tag}].temperatura_operacion", faltas)) for e in exp.equipos])
            if p.actividad == Actividad.transporte_ducto or p.tipo_instalacion == TipoInstalacion.ducto or exp.ducto:
                _ducto(doc, exp, faltas, hitl)
            _hitl(doc, ap, "el proyectista", hitl, "Criterios de diseño ante fenómenos naturales, accesos, actividades de terceros, "
                  "autorizaciones vigentes, anexo fotográfico y sistemas de seguridad por equipo; 5.1.3-5.1.4 si hay pozos o transporte "
                  "distinto a ductos.")
        elif n == 2:
            doc.add_heading("Tabla 16. Sustancias peligrosas", 3)
            _tabla(doc, ["Nombre IUPAC", "CAS", "CRETI", "Flujo", "Concentración", "Capacidad de proceso y transporte",
                         "Almacenamiento máximo", "Tipo de almacenamiento", "Cantidad de reporte"],
                   [(_celda(x.nombre, f"sustancias[{x.clave()}].nombre", faltas), _celda(x.cas, f"sustancias[{x.clave()}].cas", faltas),
                     "[FALTA EN EXPEDIENTE: CRETI]", "[FALTA EN EXPEDIENTE: flujo]", "[FALTA EN EXPEDIENTE: concentración]",
                     "[FALTA EN EXPEDIENTE: capacidad de proceso]", _celda(x.inventario_maximo, f"sustancias[{x.clave()}].inventario_maximo", faltas),
                     ", ".join(e.tipo or e.tag for e in exp.equipos if e.sustancia in (x.nombre, x.cas)) or "[FALTA EN EXPEDIENTE: tipo de almacenamiento]",
                     "[FALTA EN EXPEDIENTE: cantidad de reporte]") for x in exp.sustancias])
            faltas.append("sustancias: CRETI, flujo, concentración, capacidad de proceso y cantidad de reporte (Tabla 16)")
            _tabla(doc, ["Hoja de datos de seguridad (NOM-018-STPS-2015)"],
                   [(_celda(x.hds, f"sustancias[{x.clave()}].hds", faltas),) for x in exp.sustancias])
            _tabla(doc, ["Nodo", "Descripción", "DTI"], [(x.id, x.descripcion or "", x.dti or "") for x in exp.nodos])
            _hitl(doc, ap, "el proyectista", hitl, "Descripción del proceso por líneas, filosofía de operación y diagramas de bloques.")
        elif n == 3:
            doc.add_paragraph(f"Meteorología para el modelado (Guía ARSH 5.4.2.2): viento {METEO['viento_m_s']} m/s, estabilidad "
                              f"{METEO['estabilidad_dia']} (día) y {METEO['estabilidad_noche']} (noche).")
            _hitl(doc, ap, "el responsable técnico", hitl, "Serie meteorológica de 10 años y fenómenos naturales (atlas de riesgo).")
        elif n == 4:
            doc.add_heading("5.4.1 Identificación y jerarquización (HAZOP)", 2)
            _tabla_hazop(doc, exp, esc)
            doc.add_heading("5.4.1.4 Jerarquización de escenarios", 3)
            _tablas_27_28(doc, esc)
            _matrices_y_tabla_29(doc, exp, esc)
            doc.add_heading("5.4.2 Frecuencias y consecuencias", 2)
            _tabla(doc, ["Escenario", "Tipo", "TAG", "Sustancia"], [(e.id, e.tipo, e.tag, e.sustancia) for e in exp.escenarios])
            _tabla_radios(doc, rs)
            _hitl(doc, ap, "el equipo multidisciplinario", hitl, "Análisis preliminar (5.4.1.1), antecedentes (5.4.1.2) y frecuencias (5.4.2.1).")
        elif n == 5:
            _tabla_radios(doc, rs)
            doc.add_paragraph(f"Archivos: {mapas['kml'].name} (WGS84) y {mapas['shp'].name} (EPSG:6372). "
                              "Los radios se centran en el centroide del polígono del proyecto; los de escenarios del ducto son un buffer a lo largo del trazo.")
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
            doc.add_heading("5.8.1 Sistemas de seguridad", 2)
            _hitl(doc, "5.8.1", "el equipo multidisciplinario", hitl, "Sistemas de seguridad verificados en DTI.")
            doc.add_heading("5.8.2 Medidas preventivas", 2)
            _tabla(doc, ["Nodo", "Desviación", "Salvaguardas"], [(f.nodo, f.desviacion, f.salvaguardas or "") for f in exp.hazop])
            doc.add_heading("5.8.3 Recomendaciones técnico-operativas", 2)
            _tabla(doc, ["Nodo", "Desviación", "Recomendación"], [(f.nodo, f.desviacion, f.recomendacion) for f in exp.hazop if f.recomendacion])
        else:
            _hitl(doc, ap, "el responsable técnico", hitl,
                  "Se redacta tras el reposicionamiento (ningún escenario en región A residual)." if n == 7 else "")
    doc.add_heading("6. LOPA (Anexo 6)", 1)
    _hitl(doc, "6", "el equipo multidisciplinario", hitl, "Solo si la regulación aplicable lo exige.")
    ruta = salida / f"ARSH_{slug}.docx"
    extra = [f"Fuentes de las escalas de frecuencia y severidad (Tablas 27-28, Guía ARSH 5.4.1.4): {', '.join(H.pendiente(esc)) or 'confirmadas'}. "
             "Mientras sigan pendientes, el validador (A06) bloquea la exportación.",
             "Matriz y regiones A/B/C: definirlas con la matriz aceptada por ASEA.",
             "Centro de los radios: el modelo no trae coordenada por equipo; se usó el centroide del polígono."]
    rep = _cerrar(doc, ruta, "ARSH", exp, fecha, hitl, faltas, extra, salida)
    return {"docx": ruta, "reporte": rep, "kml": mapas["kml"], "shp": mapas["shp"], "hitl": hitl,
            "radios": rs, "interacciones": inter, "faltantes": sorted(set(faltas))}


_CASO = {"peor_caso": "PC", "mas_probable": "CMP", "alterno": "CA"}


def generar_ppa(expediente: Expediente, salida, *, fecha: date | None = None, escalas: dict | None = None) -> dict:
    """PPA según los numerales 5 a 17 de la Guía PPA 011 de ASEA (file/1059317)."""
    exp = expediente
    salida, rs = _preparar(exp, salida)
    esc = escalas or H.escalas()
    fecha = fecha or exp.fechas.elaboracion or date.today()
    slug = re.sub(r"[^\w]+", "_", exp.proyecto.nombre).strip("_")[:50] or "proyecto"
    inter = R.interacciones(exp)
    faltas, hitl = [], []
    p, u = exp.proyecto, exp.ubicacion
    doc = Document()
    doc.styles["Normal"].font.size = Pt(11)
    doc.add_heading(f"Programa para la Prevención de Accidentes (PPA) · {p.nombre}", 0)
    doc.add_paragraph(f"Fecha: {fecha:%d/%m/%Y}")

    def h(n, tit):
        doc.add_heading(f"{n}. {tit}", 1)

    def pend(num, resp, nota=""):
        _hitl(doc, f"PPA {num}", resp, hitl, nota)

    perm = exp.permisos[0] if exp.permisos else None
    h(5, "Datos Generales")
    doc.add_heading("5.1 Datos del Regulado", 2)
    _tabla(doc, ["Fracción", "Dato", "Valor"], [
        ("I", "Razón social", _v(p.promovente, "proyecto.promovente", faltas)),
        ("II", "RFC", _v(p.rfc, "proyecto.rfc", faltas)),
        ("III", "CURR", _v(p.curr, "proyecto.curr", faltas)),
        ("IV", "Autorización del SASISOPA", _v(p.autorizacion_sasisopa, "proyecto.autorizacion_sasisopa", faltas)),
        ("V", "Representante legal / correo / domicilio", f"{_v(p.representante_legal.nombre, 'proyecto.representante_legal.nombre', faltas)} / "
                                                     f"{_v(p.correo, 'proyecto.correo', faltas)} / {_v(p.domicilio, 'proyecto.domicilio', faltas)}"),
        ("VI", "Responsable técnico", _v(p.responsable_tecnico.nombre, "proyecto.responsable_tecnico.nombre", faltas)),
        ("VII", "Actividad y número de permiso", f"{_v(perm.actividad if perm else None, 'permisos[0].actividad', faltas)} / "
                                                 f"{_v(perm.numero if perm else None, 'permisos[0].numero', faltas)}")])
    doc.add_heading("5.2 Datos de la Instalación", 2)
    _tabla(doc, ["Fracción", "Dato", "Valor"], [
        ("I", "Nombre del proyecto", p.nombre),
        ("II", "Fecha de inicio de operaciones", _v(exp.fechas.inicio_operacion, "fechas.inicio_operacion", faltas)),
        ("III", "Ubicación y superficies", f"{_v(u.direccion, 'ubicacion.direccion', faltas)}; predio {_v(u.superficie_predio, 'ubicacion.superficie_predio', faltas)}; "
                                           f"obra {_v(u.superficie_obra, 'ubicacion.superficie_obra', faltas)}"),
        ("IV", "Motivo de la presentación", "[FALTA EN EXPEDIENTE: presentación inicial o actualización]"),
        ("V", "Trabajadores por turno", _v(p.trabajadores_por_turno, "proyecto.trabajadores_por_turno", faltas)),
        ("VI", "Oficio de autorización de Impacto y Riesgo Ambiental", _v(p.oficio_impacto_riesgo, "proyecto.oficio_impacto_riesgo", faltas)),
        ("VII", "Oficio de Observaciones y Recomendaciones al ERA", _v(p.oficio_observaciones_era, "proyecto.oficio_observaciones_era", faltas))])
    faltas.append("motivo de la presentación (inicial o actualización)")
    if vertices_geo(exp):
        _tabla(doc, ["Vértice", "Latitud", "Longitud"], _vertices(exp))
    pend("5.2", "el responsable técnico", "Mapa de ubicación con superficie total y utilizada, accesos y archivo vectorial (.shp, .kml o .kmz).")

    h(6, "Descripción del entorno de la Instalación donde se realizan las Actividades Altamente Riesgosas")
    doc.add_heading("Tabla 1. Principales características del entorno, colindantes de la Instalación", 3)
    _tabla(doc, ["Nombre de Instalación", "Característica del entorno", "Descripción", "Distancia (m)"],
           [(p.nombre, r.tipo.value if r.tipo else "", r.nombre, "" if r.distancia_m is None else f"{r.distancia_m:.0f}") for r in exp.receptores])
    pend("6", "el responsable técnico", "Uso de suelo, cuerpos de agua, ANP, geología, riesgos naturales, flora y fauna, población y meteorología de 10 años "
         "en un radio de 500 m; mapa a escala no mayor a 1:20 000.")

    h(7, "Descripción de las Instalaciones")
    _tabla(doc, ["TAG", "Descripción", "Capacidad", "Códigos, dimensiones y materiales"],
           [(e.tag, _v(e.tipo, f"equipos[{e.tag}].tipo", faltas), _v(e.capacidad, f"equipos[{e.tag}].capacidad", faltas),
             "[FALTA EN EXPEDIENTE: códigos, dimensiones y materiales]") for e in exp.equipos])
    faltas.append("equipos: códigos, dimensiones y materiales (7.1)")
    pend("7", "el proyectista", "Planos de localización de equipos, DFP, DTI e isométricos (7.5).")

    h(8, "Descripción de los procesos productivos y Sustancias Peligrosas")
    doc.add_heading("Tabla 2. Características de los materiales o Sustancias Peligrosas", 3)
    _tabla(doc, ["Sustancia", "CAS / ONU", "Almacenamiento máximo", "Cantidad de reporte", "Peso molecular", "LIF / LSF / toxicidad", "CRETI"],
           [(_v(x.nombre, "sustancias.nombre", faltas), _v(x.cas, f"sustancias[{x.clave()}].cas", faltas),
             _v(x.inventario_maximo, f"sustancias[{x.clave()}].inventario_maximo", faltas),
             "[FALTA EN EXPEDIENTE: cantidad de reporte]", "[FALTA EN EXPEDIENTE: peso molecular]",
             "[FALTA EN EXPEDIENTE: límites]", "[FALTA EN EXPEDIENTE: CRETI]") for x in exp.sustancias])
    faltas.append("sustancias: cantidad de reporte, peso molecular, límites y CRETI (Tabla 2)")
    pend("8", "el proyectista", "Proceso por líneas de producción, DFP, filosofía de operación; HDS (NOM-018-STPS-2015) y su procedimiento de difusión.")

    h(9, "Escenarios identificados en el Estudio de Riesgo Ambiental")
    ids = {r["escenario"] for r in rs}
    _tabla(doc, ["Clave del escenario", "Caso (PC/CMP/CA)", "Descripción"],
           [(e.id, _CASO[e.tipo], f"{e.sustancia} en {e.tag}") for e in exp.escenarios if e.id in ids])
    doc.add_heading("Tabla 3. Radios potenciales de afectación", 3)
    _tabla_radios(doc, rs)
    pend("9", "el equipo multidisciplinario", "Parámetros de la simulación, hojas de entrada y salida del simulador y planos de zonas (escala no mayor a 1:10 000).")

    h(10, "Zonas Vulnerables")
    if inter is None:
        pend("10", "el responsable técnico", "El expediente no trae receptores: la Tabla 5 queda pendiente.")
    else:
        doc.add_heading("Tabla 5. Zonas Vulnerables", 3)
        _tabla(doc, ["Clave del escenario", "Zona", "Radio (m)", "Zona vulnerable", "Tipo", "Distancia (m)"],
               [(i["escenario"], i["zona"].replace("_", " "), f"{i['radio_m']:.1f}", i["receptor"], i["tipo"],
                 "" if i["distancia_m"] is None else f"{i['distancia_m']:.1f}") for i in inter if i["dentro"] == "si"])
        if any(i["dentro"] == "SIN UBICACION" for i in inter):
            pend("10", "el responsable técnico", "Hay receptores sin ubicación ni distancia.")

    h(11, "Sistemas de Seguridad")
    _tabla(doc, ["Nodo", "Desviación", "Sistema o salvaguarda"], [(f.nodo, f.desviacion, f.salvaguardas or "") for f in exp.hazop])
    pend("11", "el equipo multidisciplinario", "Características, función, cantidad y ubicación de cada sistema, asociados a cada escenario.")

    h(12, "Medidas preventivas")
    pend("12", "el responsable técnico", "Procedimientos, programas vigentes de inspección y mantenimiento, capacitación y simulacros, firmados y con evidencia.")

    h(13, "Programa de actividades derivadas de las recomendaciones del Estudio de Riesgo Ambiental")
    doc.add_heading("Tabla 6. Plan de Acción", 3)
    _tabla(doc, ["No.", "Recomendación", "Actividad", "Responsable", "Nivel de riesgo", "Tipo (P/C/M)", "Inicio", "Terminación"],
           [(i, f.recomendacion, "", "", H.nivel(f.frecuencia, f.severidad, esc), "", "", "")
            for i, f in enumerate([x for x in exp.hazop if x.recomendacion], 1)])
    pend("13", "el responsable técnico", "Actividad, responsable, tipo de recomendación y fechas de cada fila.")

    h(14, "Plan de Atención a Emergencias")
    doc.add_heading("14.1 Plan de Atención a Emergencias Interno (PAEI)", 2)
    for campo in ("brigadas", "directorio_emergencia"):
        faltas.append(campo)
        doc.add_paragraph(f"[FALTA EN EXPEDIENTE: {campo.replace('_', ' ')}]")
    pend("14.1", "el responsable técnico", "Organigrama (titulares y suplentes), directorio (Tabla 7), equipos, rutas de evacuación y procedimientos.")
    doc.add_heading("14.2 Plan de Atención a Emergencias Externo (PAEE)", 2)
    pend("14.2", "el responsable técnico", "Grupos de apoyo (Tabla 8), recursos, rutas y procedimientos con autoridades y CLAM.")

    h(15, "Plan para atender los efectos de las liberaciones potenciales de Sustancias Peligrosas")
    pend("15", "el responsable técnico", "Procedimientos para resarcir daños a la población, reparar ecosistemas y limpiar o descontaminar.")
    h(16, "Comunicación externa")
    pend("16", "el responsable técnico", "Procedimientos para comunicar riesgos, medidas, personal de respuesta y simulacros a la población.")
    h(17, "Listado de instrumentos normativos")
    pend("17", "el responsable técnico", "Instrumentos normativos de ASEA y otras autoridades aplicables a la actividad.")

    ruta = salida / f"PPA_{slug}.docx"
    extra = ["Estructura según la Guía PPA ASEA 011 (file/1059317), numerales 5 a 17.",
             "Plazo de resolución del ASEA-00-030."]
    rep = _cerrar(doc, ruta, "PPA", exp, fecha, hitl, faltas, extra, salida)
    return {"docx": ruta, "reporte": rep, "hitl": hitl, "radios": rs, "faltantes": sorted(set(faltas))}
