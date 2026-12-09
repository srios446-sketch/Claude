"""Extractor de DOCX (párrafos y tablas) con python-docx. DOCX no tiene páginas fijas:
la procedencia indica párrafo o tabla."""

from __future__ import annotations

from pathlib import Path

import docx

from .base import Extraccion
from .tablas import interpretar_tabla
from .texto import contexto_geodesico, extraer_texto


def extraer_docx(ruta: str | Path) -> Extraccion:
    ruta = Path(ruta)
    d = docx.Document(str(ruta))
    texto = "\n".join(p.text for p in d.paragraphs)
    out = extraer_texto(texto, ruta.name, extractor="python-docx:parrafos", ubicacion_prefijo="párrafo/")
    ctx = contexto_geodesico(texto)
    for k, t in enumerate(d.tables, 1):
        filas = [[c.text for c in r.cells] for r in t.rows]
        # tablas de dos columnas "Etiqueta | valor" se leen como texto
        if filas and all(len(f) == 2 for f in filas):
            out.extend(extraer_texto("\n".join(f"{a}: {b}" for a, b in filas), ruta.name,
                                     extractor="python-docx:tabla-kv", ubicacion_prefijo=f"tabla {k}/"))
        out.extend(interpretar_tabla(filas, ruta.name, etiqueta=f"tabla {k}", contexto=ctx,
                                     extractor="python-docx:tabla"))
    return out
