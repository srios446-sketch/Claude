"""Ingesta: extractores por formato que devuelven candidatos con procedencia.

Ningún extractor escribe en el expediente; todo pasa por `consolidar`.
"""

from __future__ import annotations

from pathlib import Path

from .base import Candidato, Extraccion
from .consolidacion import ResultadoConsolidacion, consolidar, resolver_conflicto

FORMATOS = {".pdf": "pdf", ".docx": "docx", ".xlsx": "xlsx", ".xlsm": "xlsx",
            ".kml": "kml", ".kmz": "kml", ".shp": "shp"}


def extraer(ruta: str | Path) -> Extraccion:
    ruta = Path(ruta)
    tipo = FORMATOS.get(ruta.suffix.lower())
    if tipo == "pdf":
        from .pdf import extraer_pdf as f
    elif tipo == "docx":
        from .word import extraer_docx as f
    elif tipo == "xlsx":
        from .excel import extraer_xlsx as f
    elif tipo == "kml":
        from .kml import extraer_kml as f
    elif tipo == "shp":
        from .shp import extraer_shp as f
    else:
        return Extraccion(avisos=[f"{ruta.name}: formato no soportado en H2"])
    try:
        return f(ruta)
    except Exception as e:  # un archivo dañado no debe tumbar la ingesta completa
        return Extraccion(avisos=[f"{ruta.name}: error al leer ({type(e).__name__}: {e})"])


def extraer_carpeta(carpeta: str | Path) -> Extraccion:
    out = Extraccion()
    for ruta in sorted(Path(carpeta).rglob("*")):
        if not ruta.is_file() or ruta.name.startswith((".", "~$")) or ruta.name == "expediente.json":
            continue
        if ruta.suffix.lower() in (".dbf", ".shx", ".prj", ".cpg", ".md", ".json"):
            continue  # compañeros del .shp y archivos propios
        out.extend(extraer(ruta))
    return out


__all__ = ["Candidato", "Extraccion", "ResultadoConsolidacion", "consolidar", "resolver_conflicto",
           "extraer", "extraer_carpeta"]
