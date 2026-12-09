"""Guardar / cargar expediente.json y exportar un resumen legible (Markdown)."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

from .modelo import Expediente, Instrumento

NOMBRE_ARCHIVO = "expediente.json"


def guardar(exp: Expediente, ruta: str | Path) -> Path:
    """Escritura atómica: nunca deja un expediente.json a medias."""
    ruta = Path(ruta)
    if ruta.is_dir():
        ruta = ruta / NOMBRE_ARCHIVO
    ruta.parent.mkdir(parents=True, exist_ok=True)
    datos = exp.model_dump_json(indent=2, exclude_none=False)
    fd, tmp = tempfile.mkstemp(dir=ruta.parent, prefix=".expediente-", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(datos)
    os.replace(tmp, ruta)
    return ruta


def cargar(ruta: str | Path) -> Expediente:
    ruta = Path(ruta)
    if ruta.is_dir():
        ruta = ruta / NOMBRE_ARCHIVO
    return Expediente.model_validate(json.loads(ruta.read_text(encoding="utf-8")))


def _marca(exp: Expediente, ruta: str) -> str:
    p = exp.procedencia.get(ruta)
    if p is None:
        return ""
    fuentes = ", ".join(f"{f.archivo}" + (f" p.{f.pagina}" if f.pagina else "") for f in p.fuentes)
    ok = " ✔ HITL1" if p.confirmado_hitl1 else " (sin confirmar)"
    return f" — _{fuentes}_{ok}"


def resumen(exp: Expediente) -> str:
    """Resumen legible para revisión humana (HITL 1)."""
    p, u = exp.proyecto, exp.ubicacion
    L = [f"# Expediente maestro · {p.nombre or 'SIN NOMBRE'}", ""]
    L += ["## Proyecto"]
    for etiqueta, ruta, valor in [
        ("Promovente", "proyecto.promovente", p.promovente),
        ("RFC", "proyecto.rfc", p.rfc),
        ("Representante legal", "proyecto.representante_legal.nombre", p.representante_legal.nombre),
        ("Responsable técnico", "proyecto.responsable_tecnico.nombre", p.responsable_tecnico.nombre),
        ("Cédula", "proyecto.responsable_tecnico.cedula", p.responsable_tecnico.cedula),
        ("Tipo de instalación", "proyecto.tipo_instalacion", p.tipo_instalacion),
    ]:
        L.append(f"- **{etiqueta}:** {valor if valor is not None else 'POR CONFIRMAR'}{_marca(exp, ruta)}")
    L += ["", "## Ubicación",
          f"- **Municipio / estado:** {u.municipio or 'POR CONFIRMAR'}, {u.estado or 'POR CONFIRMAR'}",
          f"- **Superficie predio:** {u.superficie_predio or 'POR CONFIRMAR'}{_marca(exp, 'ubicacion.superficie_predio')}",
          f"- **Superficie obra:** {u.superficie_obra or 'POR CONFIRMAR'}{_marca(exp, 'ubicacion.superficie_obra')}"]
    if u.poligono_utm:
        pu = u.poligono_utm
        L.append(f"- **Polígono UTM:** zona {pu.zona}{pu.hemisferio}, {pu.datum}, {len(pu.vertices) - 1} vértices, "
                 f"área {pu.area_m2:,.1f} m2{_marca(exp, 'ubicacion.poligono_utm')}")
    L += ["", "## Sustancias", "| Sustancia | CAS | Inventario máx. | Estado | P op. | T op. |", "|---|---|---|---|---|---|"]
    for s in exp.sustancias:
        L.append(f"| {s.nombre} | {s.cas} | {s.inventario_maximo or ''} | {s.estado_fisico or ''} | "
                 f"{s.presion_operacion or ''} | {s.temperatura_operacion or ''} |")
    L += ["", "## Equipos", "| TAG | Tipo | Capacidad | P diseño | P op. | Sustancia |", "|---|---|---|---|---|---|"]
    for e in exp.equipos:
        L.append(f"| {e.tag} | {e.tipo or ''} | {e.capacidad or ''} | {e.presion_diseno or ''} | "
                 f"{e.presion_operacion or ''} | {e.sustancia or ''} |")
    L += ["", f"## Nodos: {len(exp.nodos)} · Receptores: {len(exp.receptores)} · Permisos: {len(exp.permisos)}", ""]
    pend = exp.conflictos_pendientes()
    L.append(f"## Conflictos pendientes: {len(pend)}")
    for c in pend:
        L.append(f"- `{c.id}` {c.campo}: " + " vs ".join(
            f"{o.valor} ({', '.join(f.archivo for f in o.fuentes)})" for o in c.opciones))
    probs = exp.coherencia()
    L += ["", f"## Coherencia: {len(probs)} observaciones"] + [f"- [{x.severidad}] {x.ruta}: {x.mensaje}" for x in probs]
    L += ["", "## Faltantes por instrumento"]
    for i in Instrumento:
        L.append(f"- **{i.value}:** {len(exp.faltantes(i))}")
    L += ["", f"## Datos sin confirmar por una persona (HITL 1): {len(exp.pendientes_hitl1())}"]
    return "\n".join(L) + "\n"


def exportar_resumen(exp: Expediente, ruta: str | Path) -> Path:
    ruta = Path(ruta)
    ruta.write_text(resumen(exp), encoding="utf-8")
    return ruta
