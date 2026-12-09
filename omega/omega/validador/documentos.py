"""Lectura de texto de los documentos de salida (.docx, .xlsx, .md) destinados a ingresar."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

EXTENSIONES = {".docx", ".xlsx", ".md", ".zip"}
CHARS_PAGINA = 2000
CARPETAS_INTERNAS = {"_interno", "interno", "borradores", "trabajo", "_trabajo"}


@dataclass
class Documento:
    ruta: Path
    relativa: str
    texto: str
    error: str | None = None


def _docx(ruta) -> str:
    import docx

    d = docx.Document(ruta if hasattr(ruta, "read") else str(ruta))
    partes = [p.text for p in d.paragraphs]
    for t in d.tables:
        for fila in t.rows:
            partes.append(" | ".join(c.text for c in fila.cells))
    for s in d.sections:
        for bloque in (s.header, s.footer):
            partes.extend(p.text for p in bloque.paragraphs)
            partes.extend(" | ".join(c.text for c in f.cells) for t in bloque.tables for f in t.rows)
    return "\n".join(partes)


def _xlsx(ruta) -> str:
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


def secciones(d) -> list[tuple[str, int, str, bool]]:
    """(título, nivel, texto, hay_tabla_con_datos) por encabezado de un docx; ignora las cajas 'SECCIÓN HITL'."""
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    out: list[list] = []
    for el in d.element.body.iterchildren():
        if el.tag.endswith("}p"):
            p = Paragraph(el, d)
            if p.style.name.startswith("Heading "):
                out.append([p.text, int(p.style.name.split()[-1]), [], False])
            elif out:
                out[-1][2].append(p.text)
        elif el.tag.endswith("}tbl") and out:
            t = Table(el, d)
            if t.rows[0].cells[0].text.startswith("SECCIÓN HITL"):
                continue
            filas = [" | ".join(c.text for c in f.cells) for f in t.rows]
            out[-1][2].extend(filas)
            out[-1][3] = out[-1][3] or any(c.text.strip() for f in t.rows[1:] for c in f.cells)
    return [(t, n, "\n".join(x for x in tx if x.strip()), tab) for t, n, tx, tab in out]


def paginas_estimadas(ruta: Path) -> int | None:
    """Páginas de un .docx/.md; None si no se puede estimar.

    atajo: un .docx no guarda páginas; se cuentan los saltos de página explícitos y, entre ellos, el texto a razón de
    CHARS_PAGINA caracteres por página (Carta, 11 pt, con tablas y espacios). Es un estimado: mejorar al convertir a PDF.
    """
    ext = Path(ruta).suffix.lower()
    if ext == ".md":
        return max(1, -(-len(Path(ruta).read_text(encoding="utf-8", errors="replace")) // CHARS_PAGINA))
    if ext != ".docx":
        return None
    import docx
    from docx.oxml.ns import qn
    total, seg = 0, 0
    for p in docx.Document(str(ruta)).element.body.iter(qn("w:p")):
        if p.find(f".//{qn('w:pageBreakBefore')}") is not None:
            total, seg = total + max(1, -(-seg // CHARS_PAGINA)), 0
        seg += sum(len(t.text or "") for t in p.iter(qn("w:t")))
        for br in p.iter(qn("w:br")):
            if br.get(qn("w:type")) == "page":
                total, seg = total + max(1, -(-seg // CHARS_PAGINA)), 0
    return total + max(1, -(-seg // CHARS_PAGINA))


def es_destinado(ruta: Path, carpeta: Path) -> bool:
    rel = ruta.relative_to(carpeta)
    if any(p.lower() in CARPETAS_INTERNAS for p in rel.parts[:-1]):
        return False
    return not rel.name.startswith(("_", "~$", ".", "Reporte_HITL"))  # los reportes HITL son de trabajo interno


def _leer(nombre: str, fuente) -> str:
    ext = Path(nombre).suffix.lower()
    if ext == ".docx":
        return _docx(fuente)
    if ext == ".xlsx":
        return _xlsx(fuente)
    b = fuente.read_bytes() if isinstance(fuente, Path) else fuente.read()
    return b.decode("utf-8", errors="replace")


def _zip(ruta: Path, rel: str) -> list[Documento]:
    """Los .docx/.xlsx/.md dentro de un .zip se revisan igual que los sueltos."""
    import zipfile
    from io import BytesIO

    out = []
    with zipfile.ZipFile(ruta) as z:
        for n in z.namelist():
            base = Path(n)
            if base.suffix.lower() not in EXTENSIONES - {".zip"} or base.name.startswith(("_", "~$", ".")) \
                    or any(p.lower() in CARPETAS_INTERNAS for p in base.parts[:-1]):
                continue
            try:
                out.append(Documento(ruta, f"{rel}/{n}", _leer(n, BytesIO(z.read(n)))))
            except Exception as e:
                out.append(Documento(ruta, f"{rel}/{n}", "", f"no se pudo leer: {type(e).__name__}: {e}"))
    return out


def leer_documentos(carpeta: Path) -> list[Documento]:
    carpeta = Path(carpeta)
    out: list[Documento] = []
    for ruta in sorted(carpeta.rglob("*")):
        if not ruta.is_file() or ruta.suffix.lower() not in EXTENSIONES or not es_destinado(ruta, carpeta):
            continue
        rel = str(ruta.relative_to(carpeta))
        try:
            if ruta.suffix.lower() == ".zip":
                out.extend(_zip(ruta, rel))
            else:
                out.append(Documento(ruta, rel, _leer(ruta.name, ruta)))
        except Exception as e:
            out.append(Documento(ruta, rel, "", f"no se pudo leer: {type(e).__name__}: {e}"))
    return out
