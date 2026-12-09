"""Lectura de texto de los documentos de salida (.docx, .xlsx, .md) destinados a ingresar."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

EXTENSIONES = {".docx", ".xlsx", ".md"}
CARPETAS_INTERNAS = {"_interno", "interno", "borradores", "trabajo", "_trabajo"}


@dataclass
class Documento:
    ruta: Path
    relativa: str
    texto: str
    error: str | None = None


def _docx(ruta: Path) -> str:
    import docx

    d = docx.Document(str(ruta))
    partes = [p.text for p in d.paragraphs]
    for t in d.tables:
        for fila in t.rows:
            partes.append(" | ".join(c.text for c in fila.cells))
    for s in d.sections:
        for bloque in (s.header, s.footer):
            partes.extend(p.text for p in bloque.paragraphs)
    return "\n".join(partes)


def _xlsx(ruta: Path) -> str:
    import openpyxl

    wb = openpyxl.load_workbook(ruta, data_only=False)
    partes = []
    for ws in wb.worksheets:
        partes.append(f"# hoja: {ws.title}")
        for fila in ws.iter_rows():
            vals = [str(c.value) for c in fila if c.value is not None]
            if vals:
                partes.append(" | ".join(vals))
    return "\n".join(partes)


def es_destinado(ruta: Path, carpeta: Path) -> bool:
    rel = ruta.relative_to(carpeta)
    if any(p.lower() in CARPETAS_INTERNAS for p in rel.parts[:-1]):
        return False
    return not rel.name.startswith(("_", "~$", "."))


def leer_documentos(carpeta: Path) -> list[Documento]:
    carpeta = Path(carpeta)
    out: list[Documento] = []
    for ruta in sorted(carpeta.rglob("*")):
        if not ruta.is_file() or ruta.suffix.lower() not in EXTENSIONES or not es_destinado(ruta, carpeta):
            continue
        rel = str(ruta.relative_to(carpeta))
        try:
            ext = ruta.suffix.lower()
            texto = _docx(ruta) if ext == ".docx" else _xlsx(ruta) if ext == ".xlsx" \
                else ruta.read_text(encoding="utf-8", errors="replace")
            out.append(Documento(ruta, rel, texto))
        except Exception as e:
            out.append(Documento(ruta, rel, "", f"no se pudo leer: {type(e).__name__}: {e}"))
    return out
