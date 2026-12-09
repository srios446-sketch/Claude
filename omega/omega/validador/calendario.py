"""Calendario de plazos: días hábiles (LFPA 28; sábados y domingos + inhábiles configurables) o naturales."""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from datetime import date, timedelta
from functools import cache
from pathlib import Path
from typing import Literal

Tipo = Literal["habiles", "naturales"]


@cache
def _datos() -> dict:
    return json.loads((Path(__file__).with_name("dias_inhabiles.json")).read_text(encoding="utf-8"))


def _fechas(anio: int) -> list[dict]:
    return _datos().get(str(anio), [])


def dias_inhabiles_por_defecto() -> set[date]:
    """Inhábiles de dias_inhabiles.json (incluye los marcados POR CONFIRMAR; ver `avisos_calendario`)."""
    return {date.fromisoformat(x["fecha"]) for k in _datos() if k.isdigit() for x in _fechas(int(k))}


def dias_inhabiles_firmes() -> set[date]:
    """Solo inhábiles con fuente firme. Para plazos que corren contra el promovente: un día dudoso cuenta como
    hábil, así la fecha límite sale antes y nunca después de la real."""
    return {date.fromisoformat(x["fecha"]) for k in _datos() if k.isdigit() for x in _fechas(int(k))
            if "POR CONFIRMAR" not in x["motivo"]}


def avisos_calendario(inicio: date, fin: date) -> list[str]:
    """Qué parte del cómputo inicio→fin no es firme: año sin datos, inhábiles POR CONFIRMAR, pendientes del año."""
    out = []
    for a in range(inicio.year, fin.year + 1):
        if not _fechas(a):
            out.append(f"sin datos de días inhábiles para {a}: solo se excluyen sábados y domingos")
        elif f"pendiente_{a}" in _datos():
            out.append(f"{a}: {_datos()[f'pendiente_{a}']}")
        dud = [x["fecha"] for x in _fechas(a) if "POR CONFIRMAR" in x["motivo"]
               and inicio < date.fromisoformat(x["fecha"]) <= fin and date.fromisoformat(x["fecha"]).weekday() < 5]
        if dud:
            out.append("cómputo depende de inhábiles POR CONFIRMAR: " + ", ".join(dud))
    return out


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

    def H(nombre, inicio, n, tp, fund, nota="", promovente=False):
        # plazo del promovente con calendario por defecto: días dudosos cuentan como hábiles (fecha más temprana)
        # atajo: si el trámite declara a mano un día dudoso, aquí también se quita; mejorar si pasa en la práctica
        dudosos = dias_inhabiles_por_defecto() - dias_inhabiles_firmes()
        lim = sumar_dias(inicio, n, tp, (inhabiles or set()) - dudosos if promovente else inhabiles)
        av = avisos_calendario(inicio, lim) if tp == "habiles" else []
        return Hito(nombre, lim, tp, fund, nota + (" — AVISO: " + "; ".join(av) if av else ""))

    reg = regimen_de(instrumento, hc, t.regimen_sasisopa)

    plazo = PLAZO_RESOLUCION_HOMOCLAVE.get(hc or "")
    if plazo is None and reg:
        plazo = PLAZO_RESOLUCION_REGIMEN[reg]
    if plazo:
        n, tp, fund = plazo
        out.append(H("Fecha límite de resolución", ing, n, tp, fund,
                     f"{n} días {tp}; sin resolución → negativa ficta (LFPA 17)"))
    if reg:
        n = PREVENCION_EMITIR[reg]
        out.append(H("Fecha límite para que la autoridad prevenga", ing, n, "habiles", "DACG art. 9/18",
                     f"{n} días hábiles (unidad 'días' = hábiles, LFPA 28)"))
    elif plazo and plazo[1] == "naturales":
        n = primer_tercio(plazo[0])
        out.append(H("Fecha límite para que la autoridad prevenga (primer tercio)", ing, n, "naturales",
                     "LFPA 17-A párr. 2",
                     f"primer tercio de {plazo[0]} naturales = {n}; base del cómputo POR CONFIRMAR (ficha CNARTyS)"))
    if t.fecha_notificacion_prevencion:
        n = max(t.plazo_subsanar_otorgado_dias or 0, PREVENCION_SUBSANAR.get(reg or "", LFPA_MIN_SUBSANAR),
                LFPA_MIN_SUBSANAR)
        out.append(H("Fecha límite para subsanar la prevención", t.fecha_notificacion_prevencion, n, "habiles",
                     "LFPA 17-A / DACG", f"{n} días hábiles desde la notificación; si no, desechamiento", promovente=True))
    if instrumento == "MIA":
        base = t.fecha_integracion or ing
        out.append(H("Integración del expediente", ing, MIA_INTEGRACION, "habiles", "REIA 21; LGEEPA 35", "≤ 10 días"))
        out.append(H("Fecha límite para solicitar información adicional", base, MIA_INFO_ADICIONAL, "habiles",
                     "REIA 22", "una sola vez, ≤ 40 días de integrado"))
        if t.fecha_solicitud_info_adicional:
            s_ = t.fecha_solicitud_info_adicional
            for k in (30, 45, 55):
                out.append(H(f"Alerta {k} días de información adicional", s_, k, "habiles", "REIA 22; LFPA 60",
                             "caducidad a los 60", promovente=True))
            out.append(H("Caducidad por no entregar información adicional", s_, MIA_SUSPENSION_MAX, "habiles",
                         "REIA 22; LFPA 60", "60 días", promovente=True))
    if t.fecha_observaciones and reg in OBSERVACIONES:
        _, resp = OBSERVACIONES[reg]
        out.append(H("Fecha límite para responder observaciones", t.fecha_observaciones, resp, "habiles",
                     "DACG Ind. 20 / Com. 11", f"{resp} días hábiles; si no, negativa", promovente=True))
    return sorted(out, key=lambda h: h.limite)
