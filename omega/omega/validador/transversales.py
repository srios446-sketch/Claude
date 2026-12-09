"""Controles transversales de causas_rechazo.md que no dependen de un documento ya generado."""

from __future__ import annotations

import re

from omega.expediente.modelo import _a_dimension, normalizar_texto
from omega.expediente.unidades import Cantidad

from .base import Contexto, Estado, Resultado, Severidad as S, TODOS, falla, no_aplica, pasa, regla
from .calendario import calcular_calendario
from .marcadores import buscar_marcadores

_NUM = r"(\d[\d,]*(?:\.\d+)?)"


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def _variantes(docs, valor: str, etiqueta: re.Pattern, rotulo: str) -> list[str]:
    """Documentos donde `valor` aparece con variante (mayúsculas, acentos, espacios) o bajo una etiqueta con otro valor."""
    vn, prob = normalizar_texto(valor), []
    for d in docs:
        if valor not in d.texto and vn in normalizar_texto(d.texto):
            prob.append(f"{d.relativa}: {rotulo} con variante (mayúsculas, acentos o espacios distintos)")
        for m in etiqueta.finditer(d.texto):
            v = m.group(1).split(" | ")[0].strip()
            if v != valor and not (v.startswith(valor) and not v[len(valor)].isalnum()):
                prob.append(f"{d.relativa}: '{rotulo}: {v[:60]}' ≠ '{valor}'")
    return prob


@regla("T01", "Coherencia: mismo nombre de proyecto, promovente y RFC, exactos, en todos los documentos", TODOS, S.P1,
       "causas_rechazo #6; Guía MIA-P I.1.1")
def t01(ctx: Contexto) -> Resultado:
    p = ctx.exp.proyecto
    if not p.nombre:
        return falla("el expediente no tiene nombre del proyecto")
    docs = ctx.documentos
    if not docs:
        return no_aplica("sin documentos en la carpeta")
    prob = _variantes(docs, p.nombre, re.compile(r"(?im)^\W*(?:nombre\s+del\s+proyecto|proyecto)\s*[:|–-]\s*(.+?)\s*$"), "Proyecto")
    if p.promovente:
        prob += _variantes(docs, p.promovente, re.compile(
            r"(?im)^\W*(?:nombre\s+del\s+promovente|promovente|raz[oó]n\s+social)\s*[:|–-]\s*(.+?)\s*$"), "Promovente")
    if p.rfc:
        # el RFC de la persona representante o responsable puede ser otro: solo se rechaza uno que no sea del expediente
        propios = {x for x in (p.rfc, p.representante_legal.rfc, p.responsable_tecnico.rfc) if x}
        rx = re.compile(r"\bRFC\b[\s:|]{1,5}([A-Za-zÑ&]{3,4}-?\d{6}-?[A-Za-z0-9]{3})\b", re.I)
        prob += [f"{d.relativa}: RFC {m.group(1)} no es el del expediente ({p.rfc})"
                 for d in docs for m in rx.finditer(d.texto) if m.group(1) not in propios]
    return falla("; ".join(prob)) if prob else pasa(f"nombre, promovente y RFC idénticos en {len(docs)} documento(s)")


@regla("T02", "Coherencia de coordenadas (expediente y documentos)", TODOS, S.P1,
       "causas_rechazo #14; LGEEPA 35 fr. III c; REIA 36")
def t02(ctx: Contexto) -> Resultado:
    prob = [f"{p.ruta}: {p.mensaje}" for p in ctx.exp.coherencia()]
    pol = ctx.exp.ubicacion.poligono_utm
    comparados = 0
    if pol:
        rx = re.compile(r"(?i)\b(?:V|v[ée]rtice\s*)(\d+)\b\D{0,20}?(\d{6}(?:\.\d+)?)[^\d\n]{1,10}(\d{6,7}(?:\.\d+)?)")
        por_id = {v.id: v for v in pol.vertices if v.id}
        for d in ctx.documentos:
            for m in rx.finditer(d.texto):
                v = por_id.get(f"V{m.group(1)}") or (pol.vertices[int(m.group(1)) - 1]
                                                       if 0 < int(m.group(1)) <= len(pol.vertices) else None)
                if v is None:
                    continue
                comparados += 1
                e, n = float(m.group(2)), float(m.group(3))
                if abs(e - v.este) > 1 or abs(n - v.norte) > 1:
                    prob.append(f"{d.relativa}: vértice {m.group(1)} = ({e:,.2f}; {n:,.2f}) ≠ expediente "
                                f"({v.este:,.2f}; {v.norte:,.2f})")
    return falla("; ".join(prob)) if prob else pasa(f"expediente coherente; {comparados} coordenada(s) de documentos comparada(s)")


def _comparar_superficie(ctx: Contexto, rx: re.Pattern, esperado: Cantidad | None, etiqueta: str) -> tuple[list[str], int]:
    prob, n = [], 0
    if esperado is None:
        return prob, n
    for d in ctx.documentos:
        for m in rx.finditer(d.texto):
            n += 1
            valor = Cantidad(valor=_num(m.group(1)), unidad=m.group(2))
            if abs(valor.canonica() - esperado.canonica()) > 0.005 * esperado.canonica():
                prob.append(f"{d.relativa}: {etiqueta} {valor} ≠ expediente {esperado}")
    return prob, n


@regla("T03", "Coherencia de superficies (predio y obra) entre expediente y documentos", TODOS, S.P1,
       "causas_rechazo #14; LGEEPA 35 fr. III c")
def t03(ctx: Contexto) -> Resultado:
    u = ctx.exp.ubicacion
    unid = r"(m2|m²|ha|hect[aá]reas)"
    rx_p = re.compile(rf"(?i)superficie\s+(?:total\s+)?del\s+predio\D{{0,30}}?{_NUM}\s*{unid}")
    rx_o = re.compile(rf"(?i)superficie\s+(?:de\s+(?:la\s+)?obra|de\s+construcci[oó]n)\D{{0,30}}?{_NUM}\s*{unid}")
    p1, n1 = _comparar_superficie(ctx, rx_p, u.superficie_predio, "predio")
    p2, n2 = _comparar_superficie(ctx, rx_o, u.superficie_obra, "obra")
    if not (n1 + n2) and not (p1 + p2):
        return no_aplica("ningún documento declara superficies reconocibles")
    prob = p1 + p2
    return falla("; ".join(prob)) if prob else pasa(f"{n1 + n2} superficie(s) de documentos coinciden con el expediente")


@regla("T04", "Coherencia de inventarios de sustancias entre expediente y documentos", TODOS, S.P1,
       "causas_rechazo #14; LGEEPA 35 fr. III c")
def t04(ctx: Contexto) -> Resultado:
    prob, n = [], 0
    for s in ctx.exp.sustancias:
        if not s.nombre or s.inventario_maximo is None:
            continue
        rx = re.compile(rf"(?i)inventario\s+m[aá]ximo\s+de\s+{re.escape(s.nombre)}\D{{0,20}}?{_NUM}\s*"
                        r"(kg|kgs|toneladas|t|m3|m³|litros|l|bbl|gal)\b")
        for d in ctx.documentos:
            for m in rx.finditer(d.texto):
                n += 1
                c = Cantidad(valor=_num(m.group(1)), unidad=m.group(2))
                a = _a_dimension([c], s.inventario_maximo.dimension, s.densidad_kg_m3)
                if a is None:
                    prob.append(f"{d.relativa}: inventario de {s.nombre} en {c.unidad} no comparable (sin densidad)")
                elif abs(a - s.inventario_maximo.canonica()) > 0.005 * s.inventario_maximo.canonica():
                    prob.append(f"{d.relativa}: inventario de {s.nombre} {c} ≠ expediente {s.inventario_maximo}")
    if not n and not prob:
        return no_aplica("ningún documento declara inventarios reconocibles")
    return falla("; ".join(prob)) if prob else pasa(f"{n} inventario(s) de documentos coinciden con el expediente")


@regla("T05", "Sin marcadores sin llenar ni datos de otro cliente en los documentos de salida", TODOS, S.P0,
       "causas_rechazo #1, #22; DACG Ind. 12 fr. II")
def t05(ctx: Contexto) -> Resultado:
    docs = ctx.documentos
    if not docs:
        return no_aplica("sin documentos en la carpeta")
    errores = [f"{d.relativa}: {d.error}" for d in docs if d.error]
    hall = buscar_marcadores(docs, ctx.tramite.nombres_ajenos)
    if errores or hall:
        det = [f"{h.documento}:{h.linea} [{h.marcador}]" for h in hall[:15]]
        extra = f" (+{len(hall) - 15} más)" if len(hall) > 15 else ""
        return falla("; ".join(errores + det) + extra)
    return pasa(f"{len(docs)} documento(s) sin marcadores")


@regla("T12", "Ningún .docx destinado a ingresar con secciones vacías", TODOS, S.P1,
       "causas_rechazo #1 (información incompleta); principio cero rechazos")
def t10(ctx: Contexto) -> Resultado:
    import docx
    from .documentos import secciones
    vacias = []
    for d in ctx.documentos:
        if d.error or not d.relativa.lower().endswith(".docx") or ".zip/" in d.relativa:
            continue  # lo del .zip lo revisa T05 con el mismo texto
        s = secciones(docx.Document(str(d.ruta)))
        vacias += [f"{d.relativa}: «{t[:50]}»" for i, (t, n, tx, tab) in enumerate(s)
                   if not tx.strip() and not tab and not (i + 1 < len(s) and s[i + 1][1] > n)]
    return falla(f"{len(vacias)} sección(es) vacía(s): {'; '.join(vacias[:6])}") if vacias else pasa("sin secciones vacías")


@regla("T06", "Pago de derechos presente", TODOS, S.P1, "causas_rechazo #1 y #5; LFPA 17-A; LFD 194-H")
def t06(ctx: Contexto) -> Resultado:
    c = ctx.tramite.pago.comprobante
    if not c:
        return falla("falta el comprobante de pago")
    if re.search(r"\.\w{2,4}$", c) and not (ctx.carpeta / c).exists():
        return falla(f"comprobante {c!r} no está en la carpeta")
    return pasa(f"comprobante {c}")


_ROLES = {"MIA": ("elabora", "suscribe"), "ARSH": ("elabora", "suscribe"), "ERA": ("elabora", "suscribe"),
          "PPA": ("elabora", "suscribe"), "SASISOPA": ("representante_legal", "responsable_tecnico")}


@regla("T07", "Firmas y responsiva presentes (quien elabora y quien suscribe)", TODOS, S.P1,
       "causas_rechazo #7; LGEEPA 35 BIS 1; REIA 36; DACG")
def t07(ctx: Contexto) -> Resultado:
    prob = []
    for rol in _ROLES[ctx.instrumento]:
        f = ctx.tramite.firmas.get(rol)
        if f is None or not f.nombre or not f.firmado:
            prob.append(f"falta firma de {rol}")
    return falla("; ".join(prob)) if prob else pasa("firmas presentes: " + ", ".join(_ROLES[ctx.instrumento]))


@regla("T08", "Calendario de plazos calculable (ingreso → prevención, información adicional, resolución)", TODOS, S.P2,
       "LFPA 17-A y 28; REIA 22; DACG; Acuerdo 26-11-2020")
def t08(ctx: Contexto) -> Resultado:
    if not ctx.tramite.fecha_ingreso:
        return no_aplica("sin fecha de ingreso: el calendario se calcula al ingresar")
    h = calcular_calendario(ctx.instrumento, ctx.tramite, ctx.inhabiles)
    if not any(x.nombre.startswith("Fecha límite de resolución") for x in h):
        return Resultado(Estado.ADVERTENCIA, "no hay plazo de resolución verificado para esta homoclave/régimen")
    res = next(x for x in h if x.nombre.startswith("Fecha límite de resolución"))
    av = res.nota.partition(" — AVISO: ")[2]
    return pasa(f"{len(h)} hito(s); resolución el {res.limite.isoformat()}" + (f" (AVISO calendario: {av})" if av else ""))


@regla("T09", "Expediente completo (campos obligatorios del instrumento)", TODOS, S.P1,
       "causas_rechazo #1; matriz insumo × documento")
def t09(ctx: Contexto) -> Resultado:
    inst = "ARSH" if ctx.instrumento in ("ERA", "PPA") else ctx.instrumento
    f = ctx.exp.faltantes(inst)
    if f:
        return falla(f"{len(f)} faltante(s): " + "; ".join(x.ruta for x in f[:10]) + (" ..." if len(f) > 10 else ""))
    return pasa("sin faltantes")


@regla("T10", "Sin conflictos de datos pendientes de resolver", TODOS, S.P1, "causas_rechazo #14 (HITL 1)")
def t10(ctx: Contexto) -> Resultado:
    c = ctx.exp.conflictos_pendientes()
    return falla("conflictos pendientes: " + ", ".join(x.id for x in c)) if c else pasa("sin conflictos pendientes")


@regla("T11", "Datos del expediente confirmados por una persona (HITL 1)", TODOS, S.P2, "causas_rechazo #14")
def t11(ctx: Contexto) -> Resultado:
    p = ctx.exp.pendientes_hitl1()
    return falla(f"{len(p)} dato(s) sin confirmar: " + ", ".join(p[:8])) if p else pasa("todo confirmado")
