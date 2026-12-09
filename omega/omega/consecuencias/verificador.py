"""Verificador independiente de consecuencias. NO produce los radios oficiales (salen de PHAST/EFFECTS):
solo recalcula con modelos de fuente pública y marca REVISAR si difiere más de ±20 % (no corrige nada).

Modelos con ecuación y fuente en cada función (ecuaciones propias, sin dependencias nuevas):
descarga de gas/líquido, flasheo, incendio de charco, bola de fuego/BLEVE y VCE equivalente TNT al 10 %.
Constantes marcadas POR CONFIRMAR provienen de memoria técnica de CCPS/TNO (ver investigacion_aloha.md §7).
No implementados (sin fuente confirmada): dardo (API 521), gas denso (Britter-McQuaid), TNT a 0.5 psi.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

from omega.expediente.modelo import EscenarioRiesgo, Expediente, ResultadoConsecuencia

R_GAS = 8.314462618   # J/mol/K
G = 9.80665
TOL_REVISAR = 0.20    # PLAN §2: ±20 %
ETA_TNT = 0.10        # [F1 p. 29] Guía ARSH: 10 % de la energía
DH_TNT = 4680.0       # kJ/kg [F8]
Z_1PSI = 17.0         # m/kg^(1/3), EPA OCA: X = 17 (W_TNT)^(1/3) [F8 Ap. C]
UMBRALES_ASEA = {"rad_alto_kw_m2": 5.0, "rad_amort_kw_m2": 1.4, "sob_alto_psi": 1.0, "sob_amort_psi": 0.5}  # Tabla 31

# Propiedades mínimas (kJ/kg, K, kg/m3). TODAS POR CONFIRMAR contra fuente (CoolProp/EPA Tabla C-2 / HDS).
PROPIEDADES = {
    "propano": dict(dHc=46333.0, gamma=1.13, M=0.04410, Tb=231.1, dHv=426.0, cp=2.5, rho_liq=500.0, estado="PORCONFIRMAR"),
    "gas lp": dict(dHc=46333.0, gamma=1.13, M=0.04410, Tb=231.1, dHv=426.0, cp=2.5, rho_liq=500.0, estado="PORCONFIRMAR"),
    "gasolina": dict(dHc=43700.0, gamma=1.05, M=0.100, Tb=370.0, dHv=350.0, cp=2.1, rho_liq=740.0, estado="PORCONFIRMAR"),
}


# ---------------------------------------------------------------- descarga
def descarga_gas_epa(HA_in2: float, Pt_psia: float, Tt_K: float, GF: float) -> float:
    """QR = HA·Pt·(1/√Tt)·GF  [lb/min; in², psia, K]. Fuente: EPA RMP OCA, Ap. D.6 [F8]."""
    return HA_in2 * Pt_psia / math.sqrt(Tt_K) * GF


def presion_critica_ratio(gamma: float) -> float:
    """r_crit = (2/(γ+1))^(γ/(γ−1)). Fuente: Brennen, choked flow [F13]; Crowl & Louvar cap. 4."""
    return (2 / (gamma + 1)) ** (gamma / (gamma - 1))


def descarga_gas(P0_Pa: float, T0_K: float, d_m: float, gamma: float, M: float, Cd: float = 1.0,
                 Pa_Pa: float = 101325.0) -> float:
    """Caudal másico de gas por orificio (kg/s). Estrangulado si Pa/P0 <= r_crit:
    m = Cd·A·P0·√[(γM/RT0)(2/(γ+1))^((γ+1)/(γ−1))]; si no:
    m = Cd·A·P0·√{(2M/RT0)(γ/(γ−1))[(Pa/P0)^(2/γ) − (Pa/P0)^((γ+1)/γ)]}. Fuente: Crowl & Louvar cap. 4 [F17]; TNO [F15]."""
    A = math.pi * d_m ** 2 / 4
    r = Pa_Pa / P0_Pa
    if r <= presion_critica_ratio(gamma):
        return Cd * A * P0_Pa * math.sqrt(gamma * M / (R_GAS * T0_K) * (2 / (gamma + 1)) ** ((gamma + 1) / (gamma - 1)))
    return Cd * A * P0_Pa * math.sqrt(2 * M / (R_GAS * T0_K) * gamma / (gamma - 1) * (r ** (2 / gamma) - r ** ((gamma + 1) / gamma)))


def descarga_liquido(P_Pa: float, d_m: float, rho: float, Cd: float = 0.61, Pa_Pa: float = 101325.0, h_m: float = 0.0) -> float:
    """ṁ = Cd·A·√[2ρ(P−Pa) + 2ρ²g·h] (kg/s). Bernoulli, Cd≈0.61 borde agudo. Fuente: Crowl & Louvar cap. 4 [F17]."""
    A = math.pi * d_m ** 2 / 4
    return Cd * A * math.sqrt(2 * rho * (P_Pa - Pa_Pa) + 2 * rho ** 2 * G * h_m)


def fraccion_flasheo(cp_kJ_kgK: float, T_K: float, Tb_K: float, dHv_kJ_kg: float) -> float:
    """f_v = 1 − exp[−Cp(T−Tb)/ΔHv] (0 si T<=Tb). Fuente: Crowl & Louvar cap. 4 [F17]; TNO [F15]."""
    return 0.0 if T_K <= Tb_K else 1 - math.exp(-cp_kJ_kgK * (T_K - Tb_K) / dHv_kJ_kg)


# ---------------------------------------------------------------- radiación
def transmisividad(x_m: float, T_c: float = 25.0, HR: float = 0.5) -> float:
    """τ = 2.02·(Pw·x)^−0.09 (Pw Pa, x m), máx. 1. Fuente: Crowl & Louvar cap. 6 (Simbeck) [F17] · POR CONFIRMAR.
    Pw por Magnus: 610.94·exp(17.625T/(T+243.04))·HR."""
    pw = HR * 610.94 * math.exp(17.625 * T_c / (T_c + 243.04))
    return min(1.0, 2.02 * (pw * max(x_m, 1e-6)) ** -0.09)


def peem_mudan(D_m: float) -> float:
    """E = 140·e^(−0.12D) + 20·(1−e^(−0.12D)) kW/m². Mudan 1984 [F22] · POR CONFIRMAR constantes."""
    return 140 * math.exp(-0.12 * D_m) + 20 * (1 - math.exp(-0.12 * D_m))


def peem_shokri_beyler(D_m: float) -> float:
    """E = 58·10^(−0.00823D) kW/m². Shokri & Beyler 1989 [F22] · POR CONFIRMAR."""
    return 58 * 10 ** (-0.00823 * D_m)


def tasa_quemado(dHc: float, dHv: float, cp: float, Tb: float, Ta: float) -> float:
    """m'' = 0.001·ΔHc/(ΔHv + Cp·(Tb−Ta)) kg/m²s (kJ/kg). Burgess; Crowl & Louvar cap. 6 [F17]."""
    return 0.001 * dHc / (dHv + cp * max(Tb - Ta, 0.0))


def longitud_llama_thomas(D_m: float, m_flux: float, rho_aire: float = 1.2) -> float:
    """L/D = 42·[m''/(ρa√(gD))]^0.61. Thomas 1963 [F15 cap. 6; F16]."""
    return D_m * 42 * (m_flux / (rho_aire * math.sqrt(G * D_m))) ** 0.61


def _resolver_x(q_fun, q_obj: float, x_min: float, x_max: float = 1e5) -> float | None:
    """x tal que q_fun(x)=q_obj (q decreciente). None si q(x_min) < q_obj."""
    if q_fun(x_min) < q_obj:
        return None
    lo, hi = x_min, x_max
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if q_fun(mid) > q_obj else (lo, mid)
    return (lo + hi) / 2


def incendio_charco_distancia(D_m: float, q_kw_m2: float, dHc: float, dHv: float, cp: float, Tb: float,
                              Ta_K: float = 298.15, T_c: float = 25.0, HR: float = 0.5, modelo: str = "mudan") -> float | None:
    """Distancia horizontal (m, desde el centro del charco) a la que la radiación cae a q.
    Fuente puntual en el centro de la llama: q = τ·E·A_s/(4π x²), A_s = πDL + πD²/4 (superficie del cilindro de llama,
    L por Thomas), x² = r² + (L/2)². Simplificación conservadora de q = E·F·τ [F17 cap. 6; F15 cap. 6]. None si no se alcanza."""
    E = peem_mudan(D_m) if modelo == "mudan" else peem_shokri_beyler(D_m)
    L = longitud_llama_thomas(D_m, tasa_quemado(dHc, dHv, cp, Tb, Ta_K))
    As = math.pi * D_m * L + math.pi * D_m ** 2 / 4
    x = _resolver_x(lambda x: transmisividad(x, T_c, HR) * E * As / (4 * math.pi * x * x), q_kw_m2, 0.1)
    if x is None:
        return None
    return math.sqrt(max(x * x - (L / 2) ** 2, 0.0))


# ---------------------------------------------------------------- bola de fuego / BLEVE
def bola_fuego_dimensiones(m_kg: float) -> tuple[float, float]:
    """CCPS: D = 5.8·m^(1/3) m; t = 0.45·m^(1/3) s (m<30 000 kg) o 2.6·m^(1/6) (mayor). [F16 cap. 3] · POR CONFIRMAR."""
    D = 5.8 * m_kg ** (1 / 3)
    t = 0.45 * m_kg ** (1 / 3) if m_kg < 30000 else 2.6 * m_kg ** (1 / 6)
    return D, t


def bola_fuego_distancia(m_kg: float, dHc: float, q_kw_m2: float, f_rad: float = 0.3, T_c: float = 25.0,
                         HR: float = 0.5) -> float | None:
    """Distancia horizontal (m) al nivel q. E = f·m·ΔHc/(π D² t) (f_rad 0.25-0.4 CCPS, POR CONFIRMAR),
    F = (D/2)²/x² (esfera), q = τ·E·F, centro a altura H = D (POR CONFIRMAR). [F16 cap. 3; F15 cap. 6]"""
    D, t = bola_fuego_dimensiones(m_kg)
    E = f_rad * m_kg * dHc / (math.pi * D * D * t)
    x = _resolver_x(lambda x: transmisividad(x - D / 2, T_c, HR) * E * (D / 2) ** 2 / (x * x), q_kw_m2, D / 2)
    if x is None:
        return None
    return math.sqrt(max(x * x - D * D, 0.0))


# ---------------------------------------------------------------- explosión TNT
def masa_tnt_kg(m_kg: float, dHc_kJ_kg: float, eta: float = ETA_TNT) -> float:
    """W_TNT = η·m·ΔHc/ΔH_TNT, η = 0.10 [F1 p. 29], ΔH_TNT = 4680 kJ/kg [F8]."""
    return eta * m_kg * dHc_kJ_kg / DH_TNT


def distancia_tnt_1psi(m_kg: float, dHc_kJ_kg: float) -> float:
    """X = 17·W_TNT^(1/3) m a 1 psi. EPA OCA [F8 Ap. C]. (0.5 psi: curva Kingery-Bulmash POR CONFIRMAR, no implementada.)"""
    return Z_1PSI * masa_tnt_kg(m_kg, dHc_kJ_kg) ** (1 / 3)


# ---------------------------------------------------------------- Pasquill (Tabla 30 Guía ARSH)
def estabilidad_pasquill(u10: float, periodo: str, radiacion: str | None = None, nubes: str | None = None) -> str:
    """Clase de Pasquill según la Tabla 30 de la Guía ARSH [F1]. radiacion: fuerte|moderada|debil;
    nubes (noche): '<=1/2' o '>=1/2'. U<2 de noche: E/F según casos_prueba C5."""
    cols = {"fuerte": 0, "moderada": 1, "debil": 2}
    if periodo == "dia":
        filas = [(2, ("A", "A-B", "B")), (3, ("A-B", "B", "C")), (5, ("B", "B-C", "C")), (6, ("C", "C-D", "D")),
                 (math.inf, ("C", "D", "D"))]
        for lim, fila in filas:
            if u10 < lim:
                return fila[cols[radiacion]]
    else:
        filas = [(2, ("E", "F")), (3, ("E", "F")), (5, ("D", "E")), (6, ("D", "D")), (math.inf, ("D", "D"))]
        for lim, fila in filas:
            if u10 < lim:
                return fila[0 if nubes == ">=1/2" else 1]
    raise ValueError("combinación no reconocida")


# ---------------------------------------------------------------- comparación
@dataclass
class Comparacion:
    escenario: str
    metrica: str
    importado_m: float | None
    verificador_m: float | None
    dif_pct: float | None
    estado: str   # OK | REVISAR | SIN MODELO | SIN DATOS
    modelo: str


def comparar(importado: float | None, calculado: float | None, tol: float = TOL_REVISAR) -> tuple[float | None, str]:
    if calculado is None or importado is None:
        return None, "SIN DATOS"
    if importado == 0:
        return None, "OK" if calculado == 0 else "REVISAR"
    dif = (calculado - importado) / importado
    return dif * 100, "REVISAR" if abs(dif) > tol else "OK"


def _props(sc: EscenarioRiesgo):
    return PROPIEDADES.get((sc.sustancia or "").strip().lower())


def _calcular(sc: EscenarioRiesgo, p: dict | None, T_c=25.0, HR=0.5) -> dict[str, tuple[float | None, str]]:
    """metrica -> (distancia, modelo). Solo lo que tiene modelo implementado y datos."""
    out: dict[str, tuple[float | None, str]] = {}
    if p is None:
        return out
    if sc.estado_fisico == "gas_licuado" and sc.orificio_pct is None and sc.inventario_kg:
        m = sc.inventario_kg
        out["rad_5_kw_m2_m"] = (bola_fuego_distancia(m, p["dHc"], 5.0, T_c=T_c, HR=HR), "BLEVE/bola de fuego CCPS")
        out["rad_1_4_kw_m2_m"] = (bola_fuego_distancia(m, p["dHc"], 1.4, T_c=T_c, HR=HR), "BLEVE/bola de fuego CCPS")
        out["sob_1_psi_m"] = (distancia_tnt_1psi(m, p["dHc"]), "VCE equivalente TNT 10 %")
    if sc.estado_fisico == "liquido" and sc.diametro_charco_m:
        a = (p["dHc"], p["dHv"], p["cp"], p["Tb"])
        out["rad_5_kw_m2_m"] = (incendio_charco_distancia(sc.diametro_charco_m, 5.0, *a, T_c=T_c, HR=HR), "incendio de charco (Mudan)")
        out["rad_1_4_kw_m2_m"] = (incendio_charco_distancia(sc.diametro_charco_m, 1.4, *a, T_c=T_c, HR=HR), "incendio de charco (Mudan)")
    return out


def verificar(exp: Expediente, T_c: float = 25.0, HR: float = 0.5) -> list[Comparacion]:
    """Compara los resultados importados (solo los confirmados en HITL 3) con el motor propio. No modifica nada."""
    esc = {e.id: e for e in exp.escenarios}
    filas: list[Comparacion] = []
    metricas = ["rad_5_kw_m2_m", "rad_1_4_kw_m2_m", "sob_1_psi_m", "sob_0_5_psi_m", "idlh_m", "tlv_m"]
    for r in exp.resultados_consecuencias:
        if not r.confirmado_hitl3 or r.escenario not in esc:
            continue
        sc = esc[r.escenario]
        calc = _calcular(sc, _props(sc), T_c, HR)
        for m in metricas:
            imp = getattr(r, m)
            if imp is None:
                continue
            if m not in calc:
                filas.append(Comparacion(sc.id, m, imp, None, None, "SIN MODELO", "sin modelo verificable o faltan datos"))
                continue
            val, modelo = calc[m]
            dif, est = comparar(imp, val)
            if val is None:
                est, modelo = "SIN DATOS", modelo + " (nivel no alcanzado)"
            filas.append(Comparacion(sc.id, m, imp, val, dif, est, modelo))
    return filas
