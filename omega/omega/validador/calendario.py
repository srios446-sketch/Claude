"""Calendario de plazos: días hábiles (LFPA 28; sábados y domingos + inhábiles configurables) o naturales."""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Literal

Tipo = Literal["habiles", "naturales"]


def dias_inhabiles_por_defecto() -> set[date]:
    """Los inhábiles oficiales del año son configuración del trámite (Tramite.dias_inhabiles): POR CONFIRMAR."""
    return set()


def es_habil(d: date, inhabiles: set[date]) -> bool:
    return d.weekday() < 5 and d not in inhabiles


def sumar_dias(inicio: date, n: int, tipo: Tipo, inhabiles: set[date] | None = None) -> date:
    """Fecha límite: el día siguiente a `inicio` es el día 1."""
    inhabiles = inhabiles or set()
    if tipo == "naturales":
        return inicio + timedelta(days=n)
    d, cont = inicio, 0
    while cont < n:
        d += timedelta(days=1)
        if es_habil(d, inhabiles):
            cont += 1
    return d


def dias_entre(inicio: date, fin: date, tipo: Tipo, inhabiles: set[date] | None = None) -> int:
    """Días transcurridos de `inicio` a `fin` (negativo si fin < inicio)."""
    if fin < inicio:
        return -dias_entre(fin, inicio, tipo, inhabiles)
    if tipo == "naturales":
        return (fin - inicio).days
    inhabiles = inhabiles or set()
    n, d = 0, inicio
    while d < fin:
        d += timedelta(days=1)
        if es_habil(d, inhabiles):
            n += 1
    return n


# ----------------------------------------------------------------- catálogo de plazos
# (días, tipo, fundamento)
PLAZO_RESOLUCION_HOMOCLAVE: dict[str, tuple[int, Tipo, str]] = {
    **{h: (82, "naturales", "Acuerdo DOF 26-11-2020 art. 1o") for h in ("015-A", "015-B", "015-C", "024")},
    "00-032": (88, "naturales", "Acuerdo DOF 26-11-2020 (ERA)"),
    "00-030": (88, "naturales", "Acuerdo DOF 26-11-2020 (PPA)"),
    "00-022": (124, "naturales", "Acuerdo DOF 26-11-2020 (SASISOPA Ind.)"),
    **{h: (82, "naturales", "Acuerdo DOF 26-11-2020 (SASISOPA Com.)") for h in ("01-005", "01-007", "01-008")},
}
PLAZO_RESOLUCION_REGIMEN: dict[str, tuple[int, Tipo, str]] = {
    "industrial_registro": (15, "habiles", "DACG Ind. art. 11"),
    "industrial_autorizacion": (90, "habiles", "DACG Ind. art. 20"),
    "comercial": (60, "habiles", "DACG Com. art. 11"),
}
# prevención: máximo para emitirla / plazo para subsanar / observaciones (plazo, respuesta)
PREVENCION_EMITIR = {"industrial_registro": 10, "industrial_autorizacion": 20, "comercial": 10}
PREVENCION_SUBSANAR = {"industrial_registro": 10, "industrial_autorizacion": 15, "comercial": 10}
OBSERVACIONES = {"industrial_autorizacion": (50, 30), "comercial": (40, 30)}
LFPA_MIN_SUBSANAR = 5          # LFPA 17-A: no menos de 5 días hábiles
MIA_INTEGRACION = 10           # REIA 21
MIA_INFO_ADICIONAL = 40        # REIA 22 (días: hábiles por LFPA 28, H-4)
MIA_SUSPENSION_MAX = 60        # REIA 22 / LFPA 60
MIA_PRORROGA_MAX = 60          # REIA 46


def primer_tercio(plazo: int) -> int:
    """La fracción cuenta como día completo (82 → 28)."""
    return math.ceil(plazo / 3)


@dataclass
class Hito:
    nombre: str
    limite: date
    tipo: str
    fundamento: str
    nota: str = ""


def regimen_de(instrumento: str, homoclave: str | None, regimen: str | None) -> str | None:
    if instrumento != "SASISOPA":
        return None
    if regimen:
        return regimen
    if homoclave == "00-022":
        return "industrial_autorizacion"
    if homoclave and homoclave.startswith("01-"):
        return "comercial"
    return None


def calcular_calendario(instrumento: str, tramite, inhabiles: set[date] | None = None) -> list[Hito]:
    """Hitos con fecha a partir de las fechas registradas en el trámite."""
    from .catalogo import normalizar_homoclave

    t = tramite
    hc = normalizar_homoclave(t.homoclave)
    out: list[Hito] = []
    if not t.fecha_ingreso:
        return out
    ing = t.fecha_ingreso
    reg = regimen_de(instrumento, hc, t.regimen_sasisopa)

    plazo = PLAZO_RESOLUCION_HOMOCLAVE.get(hc or "")
    if plazo is None and reg:
        plazo = PLAZO_RESOLUCION_REGIMEN[reg]
    if plazo:
        n, tp, fund = plazo
        out.append(Hito("Fecha límite de resolución", sumar_dias(ing, n, tp, inhabiles), tp, fund,
                        f"{n} días {tp}; sin resolución → negativa ficta (LFPA 17)"))
    # prevención
    if reg:
        n = PREVENCION_EMITIR[reg]
        out.append(Hito("Fecha límite para que la autoridad prevenga", sumar_dias(ing, n, "habiles", inhabiles),
                        "habiles", "DACG art. 9/18", f"{n} días hábiles (unidad 'días' = hábiles, LFPA 28)"))
    elif plazo and plazo[1] == "naturales":
        n = primer_tercio(plazo[0])
        out.append(Hito("Fecha límite para que la autoridad prevenga (primer tercio)",
                        sumar_dias(ing, n, "naturales", inhabiles), "naturales", "LFPA 17-A párr. 2",
                        f"primer tercio de {plazo[0]} naturales = {n}; base del cómputo POR CONFIRMAR (ficha CNARTyS)"))
    if t.fecha_notificacion_prevencion:
        n = max(t.plazo_subsanar_otorgado_dias or 0, PREVENCION_SUBSANAR.get(reg or "", LFPA_MIN_SUBSANAR),
                LFPA_MIN_SUBSANAR)
        out.append(Hito("Fecha límite para subsanar la prevención",
                        sumar_dias(t.fecha_notificacion_prevencion, n, "habiles", inhabiles), "habiles",
                        "LFPA 17-A / DACG", f"{n} días hábiles desde la notificación; si no, desechamiento"))
    # información adicional (MIA)
    if instrumento == "MIA":
        base = t.fecha_integracion or ing
        out.append(Hito("Integración del expediente", sumar_dias(ing, MIA_INTEGRACION, "habiles", inhabiles),
                        "habiles", "REIA 21; LGEEPA 35", "≤ 10 días"))
        out.append(Hito("Fecha límite para solicitar información adicional",
                        sumar_dias(base, MIA_INFO_ADICIONAL, "habiles", inhabiles), "habiles", "REIA 22",
                        "una sola vez, ≤ 40 días de integrado"))
        if t.fecha_solicitud_info_adicional:
            s = t.fecha_solicitud_info_adicional
            for k in (30, 45, 55):
                out.append(Hito(f"Alerta {k} días de información adicional", sumar_dias(s, k, "habiles", inhabiles),
                                "habiles", "REIA 22; LFPA 60", "caducidad a los 60"))
            out.append(Hito("Caducidad por no entregar información adicional",
                            sumar_dias(s, MIA_SUSPENSION_MAX, "habiles", inhabiles), "habiles",
                            "REIA 22; LFPA 60", "60 días"))
    if t.fecha_observaciones and reg in OBSERVACIONES:
        _, resp = OBSERVACIONES[reg]
        out.append(Hito("Fecha límite para responder observaciones",
                        sumar_dias(t.fecha_observaciones, resp, "habiles", inhabiles), "habiles",
                        "DACG Ind. 20 / Com. 11", f"{resp} días hábiles; si no, negativa"))
    return sorted(out, key=lambda h: h.limite)
