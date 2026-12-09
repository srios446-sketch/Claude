"""Detector de marcadores sin llenar y de datos de otro cliente."""

from __future__ import annotations

import re
from dataclasses import dataclass

from omega.expediente.modelo import normalizar_texto

# TBD, lorem, "por definir" o una celda/línea que es solo N/A, "..." o "…"
RELLENO = re.compile(r"\bTBD\b|lorem\s+ipsum|por\s+definir|(?:^|\|)\s*(?:N/?A|\.{3}|…)\s*(?:$|\|)", re.I | re.M)

PATRONES = [
    ("POR CONFIRMAR", re.compile(r"POR\s+CONFIRMAR", re.I)),
    # el .docx del ARSH escribe "PENDIENTE DE CONFIRMAR" donde el dato interno dice POR CONFIRMAR
    ("PENDIENTE DE CONFIRMAR", re.compile(r"PENDIENTE\s+DE\s+CONFIRMAR", re.I)),
    ("{{", re.compile(r"\{\{|\}\}|\{%")),
    ("XXX", re.compile(r"(?<![A-Za-z])X{3,}(?![A-Za-z])")),
    # esqueletos de O.M.E.G.A. que un responsable debe redactar (SASISOPA; MIA y ARSH también llevan recuadros HITL)
    ("HITL 4", re.compile(r"HITL\s*4", re.I)),
    ("Pendiente HITL", re.compile(r"Pendiente\s+HITL", re.I)),
    ("a revisar", re.compile(r"\ba\s+revisar\s+por\b", re.I)),
    # etiquetas y marcas internas que no pueden llegar a ASEA; texto de relleno
    ("[F#]", re.compile(r"\[F\d+\]")),
    ("HITL", re.compile(r"\bHITL\b")),
    ("Borrador ensamblado", re.compile(r"Borrador\s+ensamblado", re.I)),
    ("por designar", re.compile(r"por\s+designar", re.I)),
    ("Estado: pendiente", re.compile(r"Estado:\s*pendiente", re.I)),
    ("pipeline_", re.compile(r"pipeline_", re.I)),
    ("relleno", RELLENO),
    ("[PENDIENTE]", re.compile(r"\[\s*PENDIENTE[^\]]*\]|\bPENDIENTE\s+DE\s+LLENAR\b", re.I)),
]


@dataclass
class Hallazgo:
    documento: str
    marcador: str
    linea: int
    contexto: str


def buscar_marcadores(documentos, nombres_ajenos: list[str]) -> list[Hallazgo]:
    out: list[Hallazgo] = []
    ajenos = [(n, normalizar_texto(n)) for n in nombres_ajenos if n.strip()]
    for d in documentos:
        for i, linea in enumerate(d.texto.splitlines(), 1):
            for etiqueta, rx in PATRONES:
                if rx.search(linea):
                    out.append(Hallazgo(d.relativa, etiqueta, i, linea.strip()[:100]))
            nl = normalizar_texto(linea)
            for n, nn in ajenos:
                if nn in nl:
                    out.append(Hallazgo(d.relativa, f"nombre ajeno: {n}", i, linea.strip()[:100]))
    return out
