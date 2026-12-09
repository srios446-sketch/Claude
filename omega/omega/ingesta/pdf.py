"""Extractor de PDF (texto y tablas) con pdfplumber.

Limitación: PDF escaneado (imagen) no tiene texto; se reporta como aviso
(OCR queda fuera de H2).
"""

from __future__ import annotations

from pathlib import Path

import pdfplumber

from .base import Extraccion
from .tablas import interpretar_tabla
from .texto import contexto_geodesico, extraer_texto


def extraer_pdf(ruta: str | Path) -> Extraccion:
    ruta = Path(ruta)
    out = Extraccion()
    with pdfplumber.open(ruta) as pdf:
        paginas = [(i, p.extract_text() or "", p.extract_tables()) for i, p in enumerate(pdf.pages, 1)]
    ctx = contexto_geodesico("\n".join(t for _, t, _ in paginas))
    out.contexto.update(ctx)
    for num, texto, tablas in paginas:
        if not texto.strip():
            out.avisos.append(f"{ruta.name} p.{num}: sin texto extraíble (¿escaneo?); requiere OCR o captura manual")
            continue
        out.extend(extraer_texto(texto, ruta.name, pagina=num, extractor="pdfplumber:texto"))
        for k, filas in enumerate(tablas, 1):
            out.extend(interpretar_tabla(filas, ruta.name, pagina=num, etiqueta=f"tabla {k}",
                                         contexto=contexto_geodesico(texto) or ctx, extractor="pdfplumber:tabla"))
    return out
