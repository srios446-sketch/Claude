"""Las 17 reglas VERIFICADAS en la auditoría H1 (2026-12-09), como código."""

from __future__ import annotations

import re
from datetime import date

from . import catalogo as cat
from .base import (Contexto, Estado, Resultado, Severidad as S, TODOS, falla, no_aplica, pasa, regla)
from .calendario import (avisos_calendario, LFPA_MIN_SUBSANAR, MIA_INFO_ADICIONAL, MIA_INTEGRACION, MIA_PRORROGA_MAX,
                         MIA_SUSPENSION_MAX, OBSERVACIONES, PLAZO_RESOLUCION_HOMOCLAVE,
                         PLAZO_RESOLUCION_REGIMEN, PREVENCION_EMITIR, PREVENCION_SUBSANAR,
                         calcular_calendario, dias_entre, primer_tercio, regimen_de, sumar_dias)

SIN_MIA = {"ARSH", "ERA", "PPA", "SASISOPA"}


def _hc(ctx: Contexto) -> str | None:
    return cat.normalizar_homoclave(ctx.tramite.homoclave)


def _fmt(d: date) -> str:
    return d.isoformat()


# ------------------------------------------------------------------ R01-R02 homoclaves
@regla("R01", "Homoclave MIA / IP / exención / cambio de titular coherente con modalidad y AAR", {"MIA"}, S.P1,
       "Acuerdo DOF 26-11-2020 art. 1o; página ASEA trámites de impacto ambiental (H1 reglas 1)")
def r01(ctx: Contexto) -> Resultado:
    t, hc = ctx.tramite, _hc(ctx)
    if not hc:
        return falla("no hay homoclave del trámite (015-A, 015-B, 015-C, 024, 00-041, 00-038 o 00-017)")
    if hc not in cat.PERMITIDAS["MIA"]:
        return falla(f"homoclave {t.homoclave!r} no corresponde a un trámite de impacto ambiental verificado")
    if hc in cat.IP:
        return pasa(f"homoclave {hc}: {cat.IP[hc]}")
    mod, aar = cat.MIA[hc]
    if t.modalidad is None or t.con_aar is None:
        return falla(f"declara modalidad y AAR: {hc} es {mod} {'con' if aar else 'sin'} AAR")
    if (t.modalidad, t.con_aar) != (mod, aar):
        return falla(f"{hc} es {mod} {'con' if aar else 'sin'} AAR, pero el trámite declara {t.modalidad} "
                     f"{'con' if t.con_aar else 'sin'} AAR")
    return pasa(f"{hc} = {mod} {'con' if aar else 'sin'} AAR")


@regla("R02", "Homoclave SASISOPA / ERA / PPA correcta para el instrumento", SIN_MIA, S.P1,
       "Acuerdo DOF 26-11-2020 (H1 reglas 2)")
def r02(ctx: Contexto) -> Resultado:
    t, hc = ctx.tramite, _hc(ctx)
    if not hc:
        return falla("no hay homoclave del trámite")
    if hc not in cat.PERMITIDAS[ctx.instrumento]:
        return falla(f"homoclave {t.homoclave!r} no es válida para {ctx.instrumento} "
                     f"(permitidas: {', '.join(sorted(cat.PERMITIDAS[ctx.instrumento]))})")
    if hc in cat.SASISOPA:
        reg = t.regimen_sasisopa
        familia = cat.SASISOPA[hc]
        if hc == "00-022" and reg not in (None, "industrial_autorizacion"):
            return falla("00-022 es SASISOPA Industrial (autorización), el régimen declarado no coincide")
        if familia == "industrial" and reg is None and hc != "00-022":
            return falla("declara regimen_sasisopa (industrial_registro o industrial_autorizacion) para fijar plazos DACG")
        if familia == "industrial" and reg == "comercial" or familia == "comercial" and reg not in (None, "comercial"):
            return falla(f"homoclave {hc} ({familia}) incoherente con régimen {reg}")
    return pasa(f"homoclave {hc} válida para {ctx.instrumento}")


# ------------------------------------------------------------------ R03 plazo de resolución
@regla("R03", "Plazo de resolución con unidad correcta (naturales/hábiles) y fecha límite", TODOS, S.P1,
       "Acuerdo DOF 26-11-2020 art. 1o; DACG Ind. 11, 20; DACG Com. 11 (H1 reglas 3)")
def r03(ctx: Contexto) -> Resultado:
    t = ctx.tramite
    hc = _hc(ctx)
    reg = regimen_de(ctx.instrumento, hc, t.regimen_sasisopa)
    plazo = PLAZO_RESOLUCION_HOMOCLAVE.get(hc or "") or (PLAZO_RESOLUCION_REGIMEN.get(reg) if reg else None)
    if not plazo:
        return no_aplica("sin homoclave/régimen con plazo de resolución verificado")
    n, tipo, fund = plazo
    if t.plazo_resolucion_declarado_dias is not None:
        if (t.plazo_resolucion_declarado_dias, t.plazo_resolucion_declarado_tipo) != (n, tipo):
            return falla(f"plazo declarado {t.plazo_resolucion_declarado_dias} {t.plazo_resolucion_declarado_tipo} "
                         f"≠ {n} días {tipo} ({fund})")
    elif not t.fecha_ingreso:
        return no_aplica("sin plazo declarado ni fecha de ingreso para verificar")
    if t.fecha_ingreso:
        lim = sumar_dias(t.fecha_ingreso, n, tipo, ctx.inhabiles)
        av = avisos_calendario(t.fecha_ingreso, lim) if tipo == "habiles" else []
        return pasa(f"{n} días {tipo} ({fund}); límite de resolución {_fmt(lim)}"
                    + (f" (AVISO calendario: {'; '.join(av)})" if av else ""))
    return pasa(f"{n} días {tipo} ({fund}) coincide con lo declarado")


# ------------------------------------------------------------------ prevenciones (R04-R07)
def _prevencion(ctx: Contexto, emitir_n: int, emitir_tipo: str, subsanar_min: int) -> Resultado:
    t = ctx.tramite
    if not t.fecha_ingreso or not t.fecha_notificacion_prevencion:
        return no_aplica("sin prevención registrada")
    ing, notif = t.fecha_ingreso, t.fecha_notificacion_prevencion
    lim_emitir = sumar_dias(ing, emitir_n, emitir_tipo, ctx.inhabiles)
    otorgado = t.plazo_subsanar_otorgado_dias
    prob: list[str] = []
    if t.num_prevenciones > 1:
        prob.append(f"{t.num_prevenciones} prevenciones (solo se permite una)")
    if otorgado is not None and otorgado < subsanar_min:
        prob.append(f"plazo otorgado {otorgado} días hábiles < mínimo {subsanar_min}")
    n = max(otorgado or 0, subsanar_min)
    lim = sumar_dias(notif, n, "habiles", ctx.inhabiles)
    extemp = notif > lim_emitir
    if extemp:
        return pasa(f"prevención notificada {_fmt(notif)} después del límite {_fmt(lim_emitir)}: es extemporánea "
                    "y no puede desecharse por incompleto (LFPA 17-A párr. 3)" + ("; " + "; ".join(prob) if prob else ""))
    if t.fecha_subsanacion:
        if t.fecha_subsanacion > lim:
            prob.append(f"subsanada el {_fmt(t.fecha_subsanacion)}, después del límite {_fmt(lim)} → desechamiento")
    elif ctx.hoy > lim:
        prob.append(f"plazo para subsanar venció el {_fmt(lim)} sin subsanación → desechamiento")
    if prob:
        return falla("; ".join(prob))
    est = f"subsanada el {_fmt(t.fecha_subsanacion)}" if t.fecha_subsanacion else "pendiente de subsanar"
    return pasa(f"prevención {_fmt(notif)}; límite para subsanar {_fmt(lim)} ({n} días hábiles); {est}")


def _observaciones(ctx: Contexto, reg: str) -> Resultado | None:
    t = ctx.tramite
    if not t.fecha_observaciones:
        return None
    _, resp = OBSERVACIONES[reg]
    lim = sumar_dias(t.fecha_observaciones, resp, "habiles", ctx.inhabiles)
    if t.fecha_respuesta_observaciones:
        if t.fecha_respuesta_observaciones > lim:
            return falla(f"observaciones respondidas el {_fmt(t.fecha_respuesta_observaciones)}, "
                         f"después del límite {_fmt(lim)} ({resp} días hábiles) → negativa")
        return pasa(f"observaciones respondidas a tiempo (límite {_fmt(lim)})")
    if ctx.hoy > lim:
        return falla(f"observaciones sin responder; el límite de {resp} días hábiles venció el {_fmt(lim)} → negativa")
    return pasa(f"observaciones pendientes; límite para responder {_fmt(lim)}")


def _regla_dacg(ctx: Contexto, reg_req: str) -> Resultado:
    t = ctx.tramite
    reg = regimen_de("SASISOPA", _hc(ctx), t.regimen_sasisopa)
    if reg != reg_req:
        return no_aplica(f"el régimen del trámite no es {reg_req}")
    partes = [_prevencion(ctx, PREVENCION_EMITIR[reg], "habiles", PREVENCION_SUBSANAR[reg])]
    if reg in OBSERVACIONES:
        o = _observaciones(ctx, reg)
        if o is not None:
            partes.append(o)
    partes = [x for x in partes if x.estado != Estado.NO_APLICA]
    if not partes:
        return no_aplica("sin prevención ni observaciones registradas")
    texto = " | ".join(x.evidencia for x in partes)
    return falla(texto) if any(x.estado == Estado.FALLA for x in partes) else pasa(texto)


@regla("R04", "SASISOPA Industrial Registro: prevención 10 / subsanar 10 / resolución 15 días hábiles",
       {"SASISOPA"}, S.P0, "DACG Ind. arts. 9, 11 (H1 reglas 4)")
def r04(ctx): return _regla_dacg(ctx, "industrial_registro")


@regla("R05", "SASISOPA Industrial Autorización: prevención ≤20 / desahogo 15 / observaciones 50+30 / resolución 90 hábiles",
       {"SASISOPA"}, S.P0, "DACG Ind. arts. 18-20 (H1 reglas 5)")
def r05(ctx): return _regla_dacg(ctx, "industrial_autorizacion")


@regla("R06", "SASISOPA Comercial: prevención ≤10 + 10 / observaciones 40+30 / resolución 60 hábiles",
       {"SASISOPA"}, S.P0, "DACG Com. arts. 9-11 (H1 reglas 6)")
def r06(ctx): return _regla_dacg(ctx, "comercial")


@regla("R07", "LFPA 17-A: prevención única y por escrito; subsanar ≥5 días hábiles; si no, desechamiento",
       TODOS, S.P0, "LFPA art. 17-A párr. 1-3 (H1 reglas 7)")
def r07(ctx: Contexto) -> Resultado:
    t = ctx.tramite
    hc = _hc(ctx)
    reg = regimen_de(ctx.instrumento, hc, t.regimen_sasisopa)
    if reg:
        return _prevencion(ctx, PREVENCION_EMITIR[reg], "habiles", LFPA_MIN_SUBSANAR)
    plazo = PLAZO_RESOLUCION_HOMOCLAVE.get(hc or "")
    if plazo:
        return _prevencion(ctx, primer_tercio(plazo[0]), plazo[1], LFPA_MIN_SUBSANAR)
    return _prevencion(ctx, 10, "habiles", LFPA_MIN_SUBSANAR) if t.fecha_notificacion_prevencion \
        else no_aplica("sin prevención registrada")


# ------------------------------------------------------------------ R08-R09 MIA
@regla("R08", "MIA: integración ≤10 días; información adicional una vez en ≤40; suspensión ≤60; caducidad",
       {"MIA"}, S.P0, "REIA arts. 21-22; LGEEPA 35 y 35 BIS; LFPA 28 y 60 (H1 reglas 8)")
def r08(ctx: Contexto) -> Resultado:
    t = ctx.tramite
    if not (t.fecha_integracion or t.fecha_solicitud_info_adicional or t.num_solicitudes_info_adicional):
        return no_aplica("sin fechas de integración ni de información adicional")
    prob, ok = [], []
    if t.fecha_ingreso and t.fecha_integracion:
        d = dias_entre(t.fecha_ingreso, t.fecha_integracion, "habiles", ctx.inhabiles)
        (prob if d > MIA_INTEGRACION else ok).append(f"integración a los {d} días hábiles (máx {MIA_INTEGRACION})")
    if t.num_solicitudes_info_adicional > 1:
        prob.append(f"{t.num_solicitudes_info_adicional} solicitudes de información adicional (solo una vez)")
    s = t.fecha_solicitud_info_adicional
    base = t.fecha_integracion or t.fecha_ingreso
    if s and base:
        d = dias_entre(base, s, "habiles", ctx.inhabiles)
        (prob if d > MIA_INFO_ADICIONAL else ok).append(f"información adicional a los {d} días hábiles (máx {MIA_INFO_ADICIONAL})")
    if s:
        lim = sumar_dias(s, MIA_SUSPENSION_MAX, "habiles", ctx.inhabiles)
        if t.fecha_entrega_info_adicional:
            if t.fecha_entrega_info_adicional > lim:
                prob.append(f"información adicional entregada {_fmt(t.fecha_entrega_info_adicional)} > límite {_fmt(lim)} → caducidad")
            else:
                ok.append(f"información adicional entregada a tiempo (límite {_fmt(lim)})")
        elif ctx.hoy > lim:
            prob.append(f"información adicional sin entregar; caducó el {_fmt(lim)}")
        else:
            ok.append(f"entrega pendiente; límite {_fmt(lim)} (alertas a 30, 45 y 55 días)")
    return falla("; ".join(prob)) if prob else pasa("; ".join(ok))


@regla("R09", "MIA: prórroga ≤60 días, una sola vez, notificada en ventana", {"MIA"}, S.P1,
       "REIA art. 46; LGEEPA 35 BIS párr. 3 (H1 reglas 9)")
def r09(ctx: Contexto) -> Resultado:
    t = ctx.tramite
    if t.num_prorrogas == 0:
        return no_aplica("sin prórroga")
    prob: list[str] = []
    if t.num_prorrogas > 1:
        prob.append(f"{t.num_prorrogas} prórrogas (solo una vez)")
    if t.dias_prorroga is None or t.dias_prorroga > MIA_PRORROGA_MAX:
        prob.append(f"prórroga de {t.dias_prorroga} días (máx {MIA_PRORROGA_MAX})")
    n = t.fecha_notificacion_prorroga
    base = t.fecha_integracion or t.fecha_ingreso
    if n is None or base is None:
        prob.append("falta fecha de notificación de la prórroga o de ingreso")
    else:
        v1 = n <= sumar_dias(base, 40, "habiles", ctx.inhabiles)
        v2 = bool(t.fecha_entrega_info_adicional) and n <= sumar_dias(t.fecha_entrega_info_adicional, 10, "habiles", ctx.inhabiles)
        if not (v1 or v2):
            prob.append("notificada fuera de los 40 días posteriores a la recepción y de los 10 posteriores a la información adicional")
    return falla("; ".join(prob)) if prob else pasa(f"prórroga de {t.dias_prorroga} días, notificada {_fmt(n)}")


# ------------------------------------------------------------------ R10-R11 resolución
_CAUSALES = {
    "MIA": {"lgeepa35iiia", "lgeepa35iiib", "lgeepa35iiic"},
    "SASISOPA": {"dacgind12i", "dacgind12ii", "dacgind12iii", "dacgind21ii", "dacgcom12"},
}


def _norm_causal(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


@regla("R10", "Negativa: solo causales admitidas (MIA LGEEPA 35 fr. III a/b/c; SASISOPA DACG)", {"MIA", "SASISOPA"},
       S.P1, "LGEEPA 35 fr. III; REIA 45 fr. III; DACG Ind. 12 y 21 fr. II; DACG Com. 12 (H1 reglas 10)")
def r10(ctx: Contexto) -> Resultado:
    c = ctx.tramite.causal_negativa
    if not c:
        return no_aplica("sin resolución negativa registrada")
    ok = _CAUSALES[ctx.instrumento]
    if _norm_causal(c) in ok:
        return pasa(f"causal {c!r} admitida")
    return falla(f"causal {c!r} no está entre las admitidas ({', '.join(sorted(ok))}); revisar para impugnar")


@regla("R11", "Silencio de la autoridad = negativa ficta (MIA, ER/ERA, PPA, SASISOPA)", TODOS, S.P2,
       "LFPA art. 17 (H1 reglas 11); excepción REIA 33 solo para IP fr. I, fuera de estos instrumentos")
def r11(ctx: Contexto) -> Resultado:
    d = ctx.tramite.efecto_silencio_declarado
    if d is None:
        return no_aplica("efecto del silencio: negativa ficta (LFPA 17); no hay declaración que contrastar")
    if d != "negativa":
        return falla(f"declara efecto {d!r}: para {ctx.instrumento} el silencio es negativa ficta (LFPA 17)")
    return pasa("negativa ficta declarada, coincide con LFPA 17")


# ------------------------------------------------------------------ R12 simulación
@regla("R12", "Tabla 31 y parámetros de simulación de la Guía ARSH", {"ARSH", "ERA", "PPA"}, S.P2,
       "Guía ARSH 002 Tabla 31 y §5.4.2.2 (H1 reglas 12)")
def r12(ctx: Contexto) -> Resultado:
    s = ctx.tramite.simulacion
    if s is None:
        return falla("sin datos de simulación (escenarios, umbrales y meteorología) para verificar")
    prob: list[str] = []
    if not ({"IDLH"} <= set(s.toxico_umbrales) and ({"TLV8h"} & set(s.toxico_umbrales) or {"TLV15min"} & set(s.toxico_umbrales))):
        prob.append("umbral tóxico debe incluir IDLH y TLV8h o TLV15min")
    if sorted(s.umbral_radiacion_kw_m2) != [1.4, 5.0]:
        prob.append("radiación debe ser 5.0 y 1.4 kW/m2")
    if sorted(s.umbral_sobrepresion_psi) != [0.5, 1.0]:
        prob.append("sobrepresión debe ser 1.0 y 0.5 psi")
    tipos = {(e.tipo, e.porcentaje) for e in s.escenarios}
    if not any(t == "peor_caso" for t, _ in tipos):
        prob.append("falta escenario de peor caso")
    if ("mas_probable", 20.0) not in tipos and ("mas_probable", 20) not in tipos:
        prob.append("falta escenario más probable al 20 %")
    for pct in (20, 100):
        if ("alterno", float(pct)) not in tipos:
            prob.append(f"falta escenario alterno al {pct} %")
    if not (s.anios_datos_meteo is not None and s.anios_datos_meteo >= 10):
        if s.viento_ms != 1.5 or (s.estabilidad or "").upper().replace(" ", "") not in {"A-B", "F"}:
            prob.append("meteorología: 1.5 m/s con estabilidad A-B o F (salvo 10 años de datos)")
    if s.tnt_porcentaje != 10:
        prob.append("TNT equivalente debe ser 10 %")
    return falla("; ".join(prob)) if prob else pasa("umbrales Tabla 31, escenarios, meteorología y TNT conformes")


# ------------------------------------------------------------------ R13 ARSH vigencia
@regla("R13", "ARSH con ≤5 años y equipo multidisciplinario", {"ARSH", "SASISOPA"}, S.P0,
       "DACG Ind. Anexo I II.3-4; NOM-023-ASEA-2026 num. 8.11.1 (H1 reglas 13)")
def r13(ctx: Contexto) -> Resultado:
    a = ctx.tramite.arsh
    if a.fecha is None:
        return falla("sin fecha del ARSH vigente")
    ref = ctx.tramite.fecha_ingreso or ctx.hoy
    try:
        vence = a.fecha.replace(year=a.fecha.year + 5)
    except ValueError:
        vence = a.fecha.replace(year=a.fecha.year + 5, day=28)
    prob = []
    if ref >= vence:
        prob.append(f"ARSH del {_fmt(a.fecha)} vencido (5 años cumplidos el {_fmt(vence)})")
    if len({n.strip().casefold() for n in a.equipo_multidisciplinario if n.strip()}) < 2:
        prob.append("equipo multidisciplinario con menos de 2 integrantes")
    return falla("; ".join(prob)) if prob else pasa(f"ARSH del {_fmt(a.fecha)} vigente hasta {_fmt(vence)}; equipo de "
                                                    f"{len(a.equipo_multidisciplinario)} integrantes")


# ------------------------------------------------------------------ R14 vigencias normativas
NOM005_FIN = date(2027, 5, 24)  # CÁLCULO: 25-11-2026 + 180 días naturales (no es texto literal)
_NO_VIGENTES = [
    (re.compile(r"NOM-007-SECRE-2010", re.I), "NOM-007-SECRE-2010 no vigente"),
    (re.compile(r"NOM-007-ASEA-2016", re.I), "NOM-007-ASEA-2016 no vigente"),
    (re.compile(r"NOM-010-ASEA-2016", re.I), "NOM-010-ASEA-2016 no vigente"),
    (re.compile(r"Ley\s+de\s+Hidrocarburos", re.I), "Ley de Hidrocarburos 2014 abrogada: citar la Ley del Sector Hidrocarburos"),
]


@regla("R14", "No citar normas no vigentes (LH 2014, NOM-007-SECRE-2010, NOM-007/010-ASEA-2016, NOM-005 tras NOM-023)",
       TODOS, S.P2, "LSH DOF 18-03-2025 Trans. 2o; NOM-023-ASEA-2026; DOF 05-03-2018 (H1 reglas 14)")
def r14(ctx: Contexto) -> Resultado:
    docs = ctx.documentos
    if not docs:
        return no_aplica("sin documentos en la carpeta")
    ref = ctx.tramite.fecha_ingreso or ctx.hoy
    hallazgos: list[str] = []
    for d in docs:
        for rx, msg in _NO_VIGENTES:
            if rx.search(d.texto):
                hallazgos.append(f"{d.relativa}: {msg}")
        if ref >= NOM005_FIN and re.search(r"NOM-005-ASEA", d.texto, re.I) and not re.search(r"NOM-023-ASEA", d.texto, re.I):
            hallazgos.append(f"{d.relativa}: NOM-005-ASEA cancelada desde {_fmt(NOM005_FIN)} (cálculo); usar NOM-023-ASEA-2026")
    return falla("; ".join(hallazgos)) if hallazgos else pasa(f"{len(docs)} documento(s) sin normas no vigentes")


# ------------------------------------------------------------------ R15 Acuerdo 02-11-2026
VIGOR_ACUERDO_2026 = date(2026, 11, 3)  # día hábil siguiente al DOF 02-11-2026


@regla("R15", "Acuerdo 02-11-2026: sin trámites eliminados; 00-027 con FF-ASEA-061; aviso de pozo con nº de ARSH",
       TODOS, S.P1, "Acuerdo DOF 02-11-2026 arts. 1o-3o (H1 reglas 15)")
def r15(ctx: Contexto) -> Resultado:
    t, hc = ctx.tramite, _hc(ctx)
    ref = t.fecha_ingreso or ctx.hoy
    prob, ok = [], []
    if hc in cat.ELIMINADAS_2026 and ref >= VIGOR_ACUERDO_2026:
        prob.append(f"el trámite {hc} fue eliminado por el Acuerdo del 02-11-2026")
    if hc == "00-027":
        (ok if (t.formato or "").upper() == "FF-ASEA-061" else prob).append("00-027 requiere el formato FF-ASEA-061")
    if t.aviso_pozo:
        (ok if t.numero_autorizacion_arsh_aviso else prob).append("aviso de pozo requiere número de autorización del ARSH")
    if not prob and not ok:
        return no_aplica("el trámite no está alcanzado por el Acuerdo 02-11-2026")
    return falla("; ".join(prob)) if prob else pasa("; ".join(ok))


# ------------------------------------------------------------------ R16 pago LFD
def nivel_lfd(anp: bool | None, custf: bool | None, sar: bool | None) -> int | None:
    """LFD 194-H Tablas A y B: No=1, Sí=3, se suman; 3 → 1 (a), 5-7 → 2 (b), 9 → 3 (c). None si falta un criterio."""
    if None in (anp, custf, sar):
        return None
    suma = sum(3 if x else 1 for x in (anp, custf, sar))
    return 1 if suma == 3 else 3 if suma == 9 else 2


@regla("R16", "Pago LFD 194-H con comprobante, nivel (Tablas A/B), modalidad y cuota del año de ingreso", {"MIA"}, S.P1,
       "LFD art. 194-H, Tablas A y B (lfd_194H_tablas.md); cuota: Anexo 19 RMF vigente al pagar, POR CONFIRMAR")
def r16(ctx: Contexto) -> Resultado:
    p, t = ctx.tramite.pago, ctx.tramite
    prob: list[str] = []
    if not p.comprobante:
        prob.append("falta comprobante de pago")
    faltan = [n for n, v in (("lfd_anp", t.lfd_anp), ("lfd_custf", t.lfd_custf),
                             ("lfd_sustancia_altamente_riesgosa", t.lfd_sustancia_altamente_riesgosa)) if v is None]
    calc = nivel_lfd(t.lfd_anp, t.lfd_custf, t.lfd_sustancia_altamente_riesgosa)
    if faltan:
        prob.append("nivel no calculable, faltan criterios de la Tabla A: " + ", ".join(faltan))
    if p.nivel is None:
        prob.append("falta nivel (1-3) de la Tabla A/B")
    elif calc is not None and p.nivel != calc:
        prob.append(f"nivel declarado {p.nivel} ≠ nivel calculado {calc} (Tablas A/B)")
    if p.modalidad is None:
        prob.append("falta modalidad (particular/regional) del pago")
    elif t.modalidad and p.modalidad != t.modalidad:
        prob.append(f"pago de modalidad {p.modalidad} ≠ trámite {t.modalidad}")
    if p.monto is None or p.monto <= 0:
        prob.append("falta monto pagado")
    anio = (t.fecha_ingreso or ctx.hoy).year
    if p.ejercicio != anio:
        prob.append(f"cuota del ejercicio {p.ejercicio} ≠ año de ingreso {anio}")
    if not p.fuente_cuota:
        prob.append("falta la fuente de la cuota (Anexo 19 RMF vigente al día de pago)")
    return falla("; ".join(prob)) if prob else pasa(
        f"pago nivel {p.nivel} = calculado; {p.modalidad} ejercicio {p.ejercicio} con fuente {p.fuente_cuota}; "
        "monto/cuota del año POR CONFIRMAR contra el Anexo 19 RMF")


# ------------------------------------------------------------------ R17 entregables Guía MIA-P
@regla("R17", "Entregables Guía MIA-P: impreso, 4 memorias, versión pública, resumen ≤20 cuartillas, SHP/KML Lambert",
       {"MIA"}, S.P3, "Guía MIA-P caps. II y VIII (práctica ASEA, no normativa) (H1 reglas 17)")
def r17(ctx: Contexto) -> Resultado:
    e = ctx.tramite.entregables
    prob: list[str] = []
    if not e.impreso_ambos_lados:
        prob.append("falta impreso por ambos lados")
    if e.memorias_usb < 4:
        prob.append(f"{e.memorias_usb} memorias (se piden 4)")
    if not e.version_publica_testada:
        prob.append("falta versión pública testada")
    if e.resumen_cuartillas is None or e.resumen_cuartillas > 20:
        prob.append(f"resumen de {e.resumen_cuartillas} cuartillas (máx 20)")
    if not e.shp_kml_lambert_wgs84:
        prob.append("falta SHP/KML en Lambert WGS84")
    return falla("; ".join(prob)) if prob else pasa("entregables completos (práctica, no normativa)")
