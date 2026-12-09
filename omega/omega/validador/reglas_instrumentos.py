"""Reglas H7 para los entregables generados de MIA, ARSH/ERA y PPA (revisan los archivos de la carpeta)."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from .base import Contexto, Resultado, Severidad as S, falla, no_aplica, pasa, regla, bloqueada
from .documentos import es_destinado, secciones
from .marcadores import RELLENO

ARSH = {"ARSH", "ERA"}
# Tabla 31 de la Guía ARSH 2020: nombres de criterio que usa omega.arsh.radios
TABLA_31 = {"rad_5_kw_m2_m", "sob_1_psi_m", "idlh_m", "rad_1_4_kw_m2_m", "sob_0_5_psi_m", "tlv_m"}
FIRMAS_PLANO = ("Elabora", "Revisa", "Autoriza")


def _archivos(ctx: Contexto, patron: str) -> list[Path]:
    return [p for p in sorted(ctx.carpeta.rglob(patron)) if p.is_file() and es_destinado(p, ctx.carpeta)]


def _docx(ctx: Contexto, patron: str):
    import docx
    rutas = _archivos(ctx, patron)
    return (docx.Document(str(rutas[0])), rutas[0]) if rutas else (None, None)


def _sin_acentos(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def _cartografia(ctx: Contexto) -> str | None:
    """None si hay SHP (con .prj EPSG:6372) y KML; si no, el problema."""
    from pyproj import CRS
    shp, kml = _archivos(ctx, "*.shp"), _archivos(ctx, "*.kml")
    if not shp or not kml:
        return f"falta {'SHP' if not shp else 'KML'}"
    for s in shp:
        prj = s.with_suffix(".prj")
        if not prj.exists() or CRS.from_wkt(prj.read_text(encoding="utf-8")).to_epsg() != 6372:
            return f"{s.name} sin .prj o no está en EPSG:6372"
    return None


# ------------------------------------------------------------------ MIA
@regla("M01", "MIA: todos los subapartados de estructura.json presentes en el .docx y en orden", {"MIA"}, S.P1,
       "Guía 014 MIA-P ASEA (índice, estructura.json); causas_rechazo #8")
def m01(ctx: Contexto) -> Resultado:
    from omega.mia import cargar_estructura
    d, ruta = _docx(ctx, "MIA_*.docx")
    if d is None:
        return falla("no hay MIA_*.docx en la carpeta")
    esperados = [s["id"] for c in cargar_estructura()["capitulos"] for s in c["subapartados"]]
    hallados = [p.text.split(" ", 1)[0] for p in d.paragraphs if p.style.name == "Heading 2"]
    faltan = [i for i in esperados if i not in hallados]
    if faltan:
        return falla(f"{ruta.name}: faltan {len(faltan)} subapartado(s): {', '.join(faltan[:8])}")
    if [i for i in hallados if i in esperados] != esperados:
        return falla(f"{ruta.name}: los subapartados no están en el orden de la guía")
    return pasa(f"{len(esperados)} subapartados en orden")


@regla("M02", "MIA: sin secciones HITL pendientes de redactar y firmar", {"MIA"}, S.P1,
       "causas_rechazo #7 (firma de quien elabora y suscribe); Guía MIA-P cap. I")
def m02(ctx: Contexto) -> Resultado:
    d, ruta = _docx(ctx, "MIA_*.docx")
    if d is None:
        return falla("no hay MIA_*.docx en la carpeta")
    n = sum(1 for t in d.tables for c in t._cells if c.text.startswith("SECCIÓN HITL"))
    return falla(f"{ruta.name}: {n} sección(es) HITL sin redactar ni firmar") if n else pasa("sin HITL pendiente")


@regla("M03", "MIA: resumen ejecutivo de 20 cuartillas o menos", {"MIA"}, S.P1,
       "Guía MIA-P cap. II y VIII; causas_rechazo #8")
def m03(ctx: Contexto) -> Resultado:
    from omega.mia import validar_resumen
    r = _archivos(ctx, "Resumen_ejecutivo*.docx")
    if not r:
        return falla("no hay Resumen_ejecutivo*.docx en la carpeta")
    from omega.sasisopa.generador import _texto_docx
    n, ok = validar_resumen(r[0])
    if n < 1 or re.search(r"HITL|por designar|Secciones pendientes", _texto_docx(r[0]), re.I) or RELLENO.search(_texto_docx(r[0])):
        return falla(f"{r[0].name}: resumen vacío, con relleno o que aún lista secciones pendientes")
    return pasa(f"{n} cuartilla(s)") if ok else falla(f"{r[0].name}: {n} cuartillas (máx 20)")


@regla("M04", "MIA: SHP y KML presentes y en EPSG:6372", {"MIA"}, S.P1,
       "Guía MIA-P VIII.1.2; causas_rechazo #8 (SHP/KML en Lambert)")
def m04(ctx: Contexto) -> Resultado:
    p = _cartografia(ctx)
    return falla(p) if p else pasa("SHP en EPSG:6372 y KML presentes")


@regla("M05", "MIA: matriz de Leopold presente y llena donde hay interacción", {"MIA"}, S.P1,
       "Guía MIA-P cap. V (identificación de impactos); mia/estructura.json")
def m05(ctx: Contexto) -> Resultado:
    import openpyxl
    r = _archivos(ctx, "Matriz_Leopold*.xlsx")
    if not r:
        return falla("no hay Matriz_Leopold*.xlsx en la carpeta")
    wb = openpyxl.load_workbook(r[0], data_only=True)
    if not {"Magnitud", "Importancia"} <= set(wb.sheetnames):
        return falla(f"{r[0].name}: faltan las hojas Magnitud e Importancia")
    mag, imp = (list(wb[h].iter_rows(min_row=6, min_col=3, values_only=True)) for h in ("Magnitud", "Importancia"))
    if len(mag) != len(imp):
        return falla(f"{r[0].name}: Magnitud e Importancia no tienen las mismas actividades")
    valido = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and 1 <= abs(v) <= 10  # noqa: E731
    inter = malas = 0
    for fm, fi in zip(mag, imp):
        hay = [(a, b) for a, b in zip(fm, fi) if a not in (None, "") or b not in (None, "")]
        if not hay:
            malas += 1  # actividad sin ninguna interacción
        inter += len(hay)
        malas += sum(1 for a, b in hay if not (valido(a) and valido(b)))
    if not inter or malas:
        return falla(f"{r[0].name}: matriz vacía o con {malas} celda(s)/actividad(es) de magnitud o importancia sin llenar (número 1-10)")
    return pasa(f"{r[0].name}: {inter} interacciones con magnitud e importancia")


@regla("M06", "MIA: versión pública testada presente", {"MIA"}, S.P1,
       "Guía MIA-P VIII.1.1 (versión pública); causas_rechazo #8")
def m06(ctx: Contexto) -> Resultado:
    r = [p for p in _archivos(ctx, "*") if "publica" in _sin_acentos(p.stem)]
    return pasa(r[0].name) if r else falla("no hay archivo de versión pública (nombre con 'publica')")


@regla("M07", "MIA: cada subapartado con contenido (≥40 palabras o tabla de datos)", {"MIA"}, S.P1,
       "Guía MIA-P (todos los apartados se contestan); causas_rechazo #8")
def m07(ctx: Contexto) -> Resultado:
    d, ruta = _docx(ctx, "MIA_*.docx")
    if d is None:
        return falla("no hay MIA_*.docx en la carpeta")
    malas = [t.split(" ", 1)[0] for t, n, tx, tab in secciones(d) if n == 2 and not tab and len(tx.split()) < 40]
    return falla(f"{ruta.name}: {len(malas)} subapartado(s) vacíos o de menos de 40 palabras: {', '.join(malas[:8])}") \
        if malas else pasa("todos los subapartados con contenido")


# ------------------------------------------------------------------ ARSH / ERA
@regla("A01", "ARSH: HITL 2 cumplido (HAZOP confirmado en sesión por una persona)", ARSH, S.P1,
       "Guía ARSH 2020 §5.4.1.3; causas_rechazo #17")
def a01(ctx: Contexto) -> Resultado:
    h = ctx.exp.hazop
    if not h:
        return falla("el expediente no tiene filas HAZOP")
    sin = [f"{f.nodo}/{f.desviacion}" for f in h if not f.confirmado_por]
    return falla(f"{len(sin)} fila(s) HAZOP sin confirmar: {', '.join(sin[:5])}") if sin else pasa(f"{len(h)} fila(s) confirmadas")


@regla("A02", "ARSH: HITL 3 cumplido (resultados de consecuencias confirmados)", ARSH, S.P1,
       "Guía ARSH 2020 §5.4.2.2; causas_rechazo #17")
def a02(ctx: Contexto) -> Resultado:
    rs = ctx.exp.resultados_consecuencias
    if not rs:
        return falla("el expediente no tiene resultados de consecuencias")
    sin = [r.escenario for r in rs if not (r.confirmado_hitl3 and r.confirmado_por)]
    return falla(f"sin confirmar HITL 3: {', '.join(sin)}") if sin else pasa(f"{len(rs)} resultado(s) confirmados")


@regla("A03", "ARSH: radios del documento con criterios y valores de la Tabla 31", ARSH, S.P2,
       "Guía ARSH 2020 Tabla 31; causas_rechazo #16")
def a03(ctx: Contexto) -> Resultado:
    from omega.arsh import SinResultadosConfirmados, radios
    d, ruta = _docx(ctx, "ARSH_*.docx")
    if d is None:
        return falla("no hay ARSH_*.docx en la carpeta")
    try:
        esperado = {(r["escenario"], r["zona"].replace("_", " "), f"{r['radio_m']:.1f}", r["criterio"]) for r in radios(ctx.exp)}
    except SinResultadosConfirmados as e:
        return falla(str(e))
    tablas = [t for t in d.tables if t.rows[0].cells[-1].text == "Criterio (Tabla 31)"]
    filas = {tuple(c.text for c in f.cells) for t in tablas for f in t.rows[1:]}
    if not filas:
        return falla(f"{ruta.name}: no tiene tabla de radios (Criterio Tabla 31)")
    malos = [f for f in filas if f[3] not in TABLA_31 or f not in esperado]
    return falla(f"{ruta.name}: radios fuera de Tabla 31 o distintos a los confirmados: {malos[:3]}") if malos else pasa(f"{len(filas)} radio(s) conformes")


@regla("A04", "ARSH: KML y SHP de radios presentes y en EPSG:6372", ARSH, S.P1,
       "pipeline_ARSH R11 (planos de radios, salida KML); Guía ARSH 2020 §5.5")
def a04(ctx: Contexto) -> Resultado:
    p = _cartografia(ctx)
    return falla(p) if p else pasa("SHP en EPSG:6372 y KML presentes")


@regla("A05", "ARSH: firmas de quien elabora, revisa y autoriza en planos", ARSH, S.P2,
       "Guía ARSH 2020 §5.5; causas_rechazo #18 (observaciones, no prevención)")
def a05(ctx: Contexto) -> Resultado:
    d, ruta = _docx(ctx, "ARSH_*.docx")
    if d is None:
        return falla("no hay ARSH_*.docx en la carpeta")
    firmas = {f.cells[0].text: (f.cells[1].text.strip(), f.cells[2].text.strip())
              for t in d.tables if [c.text for c in t.rows[0].cells] == ["Función", "Nombre", "Firma"] for f in t.rows[1:]}
    sin = [x for x in FIRMAS_PLANO if not all(firmas.get(x, ("", ""))) ]
    return falla(f"{ruta.name}: sin nombre y firma: {', '.join(sin)}") if sin else pasa("tres firmas presentes")


@regla("A06", "ARSH: fuentes de las escalas de frecuencia y severidad confirmadas", ARSH, S.P1,
       "Guía ARSH 2020 §5.4.1.4 (valores justificados con base de datos propia o bibliografía, indicando la fuente)")
def a06(ctx: Contexto) -> Resultado:
    from omega.arsh.hazop import escalas, pendiente
    p = pendiente(escalas())
    return falla(f"fuente sin confirmar en las escalas: {', '.join(p)}") if p else pasa("fuentes de las escalas confirmadas")


# ------------------------------------------------------------------ PPA
@regla("P01", "PPA: existe el documento (el ERA ingresa junto con el PPA)", {"PPA"}, S.P1,
       "ficha ASEA-00-032 (ERA ingresa con el PPA); auditoría H1 PLAN_22DIC")
def p01(ctx: Contexto) -> Resultado:
    r = _archivos(ctx, "PPA_*.docx")
    return pasa(r[0].name) if r else falla("no hay PPA_*.docx en la carpeta")


@regla("B08", "PPA referencia los escenarios del ARSH (todos con resultados confirmados)", {"PPA"}, S.P1,
       "Guía PPA 011 ASEA numeral 9.1 (catálogo de escenarios del ERA con sus radios) y 10.1")
def b08(ctx: Contexto) -> Resultado:
    from omega.arsh import SinResultadosConfirmados, radios
    d, ruta = _docx(ctx, "PPA_*.docx")
    if d is None:
        return falla("no hay PPA_*.docx en la carpeta")
    try:
        ids = {r["escenario"] for r in radios(ctx.exp)}
    except SinResultadosConfirmados as e:
        return falla(str(e))
    claves = {c.text for t in d.tables if t.rows[0].cells[0].text == "Clave del escenario" for f in t.rows[1:] for c in f.cells[:1]}
    faltan = sorted(ids - claves)
    return falla(f"{ruta.name}: escenarios del ERA que el PPA no referencia: {', '.join(faltan)}") if faltan else pasa(f"{len(ids)} escenario(s) referenciados")


# ------------------------------------------------------------------ SASISOPA
def _regimen(ctx: Contexto) -> str | None:
    from .calendario import regimen_de
    from .catalogo import normalizar_homoclave
    t = ctx.tramite
    return regimen_de("SASISOPA", normalizar_homoclave(t.homoclave), t.regimen_sasisopa)


@regla("S01", "SASISOPA: documento puente por numeral con Tomo/Sección/Página", {"SASISOPA"}, S.P1,
       "DACG ind. art. 8 fr. III y Anexo II; DACG com. Anexo II col. B (Documento Puente)")
def s01(ctx: Contexto) -> Resultado:
    import openpyxl
    from omega.sasisopa.generador import cargar_anexos
    reg = _regimen(ctx)
    if reg == "industrial_autorizacion":
        return no_aplica("el documento puente va con el Registro (art. 8 fr. III), no con la Autorización")
    rutas = _archivos(ctx, "Matriz_cumplimiento_SASISOPA.xlsx")
    if not rutas:
        return falla("no hay Matriz_cumplimiento_SASISOPA.xlsx con la hoja 'Documento puente'")
    wb = openpyxl.load_workbook(rutas[0], read_only=True)
    if "Documento puente" not in wb.sheetnames:
        return falla(f"{rutas[0].name}: falta la hoja 'Documento puente'")
    filas = list(wb["Documento puente"].iter_rows(min_row=2, values_only=True))
    vacias = [f"{f[2]}" for f in filas
              if not (f[4] and f[-1] and re.search(r"p\.\s*\d+", str(f[-1])) and f[5] and (ctx.carpeta / str(f[5])).exists())]
    if vacias or not filas:
        return falla(f"documento puente sin documento existente o sin Tomo/Sección/Página (p. N) en numerales: {', '.join(vacias[:8]) or 'todos'}")
    if reg:
        clave = "comercial" if reg == "comercial" else "industrial"
        esperadas = sum(len(a["numerales"]) for a in cargar_anexos()["anexo_ii"][clave])
        if len(filas) != esperadas:
            return falla(f"documento puente con {len(filas)} fila(s); el Anexo II {clave} tiene {esperadas} numerales")
    return pasa(f"{len(filas)} numeral(es) con documento y ubicación")


@regla("S02", "SASISOPA: Programa de Implementación presente", {"SASISOPA"}, S.P1,
       "DACG ind. art. 17 fr. II (firmado, máx. 2 años); DACG com. art. 8 fr. III y art. 27")
def s02(ctx: Contexto) -> Resultado:
    if _regimen(ctx) == "industrial_registro":
        return no_aplica("el Programa de Implementación va con la Autorización (art. 17 fr. II)")
    r = _archivos(ctx, "PI-00_*.docx")
    return pasa(r[0].name) if r else falla("no hay PI-00_*.docx (Programa de Implementación) en la carpeta")


@regla("S03", "SASISOPA: dictamen del Tercero autorizado presente", {"SASISOPA"}, S.P1,
       "DACG ind. art. 8 fr. IV (Dictamen de Conformación); DACG com. art. 8 fr. III y art. 28 fr. II")
def s03(ctx: Contexto) -> Resultado:
    if _regimen(ctx) == "industrial_autorizacion":
        return no_aplica("el art. 17 industrial no lista dictamen del Tercero; sí el art. 8 fr. IV (Registro)")
    d = ctx.tramite.dictamen_tercero
    if not d:
        return falla("falta tramite.dictamen_tercero (dictamen del Tercero autorizado por la Agencia)")
    if re.search(r"\.\w{2,4}$", d) and not (ctx.carpeta / d).exists():
        return falla(f"dictamen {d!r} no está en la carpeta")
    return pasa(f"dictamen {d}")


@regla("S04", "SASISOPA: «Desarrollo técnico» de cada elemento con ≥40 palabras y sin relleno", {"SASISOPA"}, S.P1,
       "DACG art. 8 fr. III y Anexo II (cada elemento se desarrolla en el documento puente)")
def s04(ctx: Contexto) -> Resultado:
    import docx
    titulos = {"4. Desarrollo técnico", "Compromisos de la alta dirección", "3. Contenido del manual"}
    malos, n = [], 0
    for ruta in _archivos(ctx, "E*.docx") + _archivos(ctx, "M-00*.docx"):
        n += 1
        sec = [tx for t, _, tx, _ in secciones(docx.Document(str(ruta))) if t in titulos]
        if not sec or any(len(tx.split()) < 40 or RELLENO.search(tx) for tx in sec):
            malos.append(ruta.name)
    if not n:
        return falla("no hay documentos E*.docx / M-00*.docx")
    return falla(f"{len(malos)} documento(s) con sección técnica vacía, corta o de relleno: {', '.join(malos[:6])}") \
        if malos else pasa(f"{n} documento(s) con desarrollo técnico")
