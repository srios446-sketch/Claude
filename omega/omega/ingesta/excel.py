"""Extractor de XLSX con openpyxl: cada hoja se lee como tabla y como pares etiqueta/valor."""

from __future__ import annotations

from pathlib import Path

import openpyxl

from .base import Extraccion
from .tablas import interpretar_tabla
from .texto import contexto_geodesico, extraer_texto


def extraer_xlsx(ruta: str | Path) -> Extraccion:
    ruta = Path(ruta)
    wb = openpyxl.load_workbook(ruta, data_only=True, read_only=True)
    out = Extraccion()
    try:
        for ws in wb.worksheets:
            filas = [list(r) for r in ws.iter_rows(values_only=True)]
            kv = "\n".join(f"{f[0]}: {f[1]}" for f in filas
                           if len(f) >= 2 and isinstance(f[0], str) and f[1] not in (None, ""))
            ctx = contexto_geodesico(kv + "\n" + ws.title)
            out.extend(extraer_texto(kv, ruta.name, extractor="openpyxl:kv", ubicacion_prefijo=f"hoja {ws.title}/"))
            out.extend(interpretar_tabla(filas, ruta.name, etiqueta=f"hoja {ws.title}", contexto=ctx,
                                         extractor="openpyxl:tabla"))
    finally:
        wb.close()
    return out
