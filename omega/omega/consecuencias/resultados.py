"""Importa resultados de PHAST/EFFECTS (Excel/CSV) con validación estricta y los guarda en el expediente.

Columnas obligatorias (todas deben estar, ni una más):
  escenario, unidad_distancia (m|ft|km), rad_5_kw_m2, rad_1_4_kw_m2, sob_1_psi, sob_0_5_psi, idlh, tlv
Opcionales: modelo y los niveles de OPCIONALES. Las distancias vacías = el software no alcanzó ese nivel / no aplica; al menos una por fila.
HITL 3: sin `confirmado=True` y nombre de la persona no se guarda nada.
"""
from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

from openpyxl import load_workbook

from omega.expediente.modelo import Expediente, ResultadoConsecuencia

COLUMNAS = ["escenario", "unidad_distancia", "rad_5_kw_m2", "rad_1_4_kw_m2", "sob_1_psi", "sob_0_5_psi", "idlh", "tlv"]
_CAMPOS = {"rad_5_kw_m2": "rad_5_kw_m2_m", "rad_1_4_kw_m2": "rad_1_4_kw_m2_m", "sob_1_psi": "sob_1_psi_m",
           "sob_0_5_psi": "sob_0_5_psi_m", "idlh": "idlh_m", "tlv": "tlv_m"}
# opcionales (Tabla 31: daño a equipos 12.5-37.5 kW/m² y 3-10 psi; TLV 15 min y 8 h) y modelo usado
OPCIONALES = ["modelo", "rad_12_5_kw_m2", "rad_37_5_kw_m2", "sob_3_psi", "sob_10_psi", "tlv_15min", "tlv_8h"]
_CAMPOS.update({c: c + "_m" for c in OPCIONALES[1:]})
_FACTOR = {"m": 1.0, "ft": 0.3048, "km": 1000.0}
_LONG = set(_FACTOR)


class ErrorResultados(ValueError):
    pass


def _leer(ruta: Path) -> list[dict]:
    if ruta.suffix.lower() == ".csv":
        with open(ruta, encoding="utf-8-sig", newline="") as f:
            return [dict(r) for r in csv.DictReader(f)]
    if ruta.suffix.lower() in (".xlsx", ".xlsm"):
        ws = load_workbook(ruta, read_only=True, data_only=True).worksheets[0]
        filas = list(ws.iter_rows(values_only=True))
        if not filas:
            raise ErrorResultados("archivo vacío")
        enc = [str(c).strip() if c is not None else "" for c in filas[0]]
        return [dict(zip(enc, r)) for r in filas[1:] if any(c is not None for c in r)]
    raise ErrorResultados(f"formato no soportado: {ruta.suffix} (usa .xlsx o .csv)")


def validar(ruta: str | Path, exp: Expediente) -> list[ResultadoConsecuencia]:
    """Valida columnas, unidades y valores; devuelve resultados en metros (sin procedencia confirmada)."""
    ruta = Path(ruta)
    filas = _leer(ruta)
    if not filas:
        raise ErrorResultados("sin filas de resultados")
    cols = [str(c).strip() for c in filas[0].keys()]
    falta = [c for c in COLUMNAS if c not in cols]
    sobra = [c for c in cols if c not in COLUMNAS + OPCIONALES]
    if falta or sobra:
        raise ErrorResultados(f"columnas inválidas. Faltan: {falta or '-'}; sobran: {sobra or '-'}. Esperadas: {COLUMNAS}")
    ids = {e.id for e in exp.escenarios}
    vistos, out, errs = set(), [], []
    for n, r in enumerate(filas, start=2):
        esc = str(r["escenario"] or "").strip()
        if esc not in ids:
            errs.append(f"fila {n}: escenario {esc!r} no está en el expediente")
            continue
        if esc in vistos:
            errs.append(f"fila {n}: escenario {esc} duplicado")
        vistos.add(esc)
        u = str(r["unidad_distancia"] or "").strip()
        if u not in _LONG:
            errs.append(f"fila {n}: unidad_distancia {u!r} inválida (use m, ft o km)")
            continue
        vals = {}
        for col, campo in _CAMPOS.items():
            v = r.get(col)
            if v is None or str(v).strip() == "":
                vals[campo] = None
                continue
            try:
                x = float(str(v).replace(",", ""))
            except ValueError:
                errs.append(f"fila {n}: {col}={v!r} no es numérico")
                continue
            if x < 0 or x != x:
                errs.append(f"fila {n}: {col}={v!r} debe ser >= 0")
                continue
            vals[campo] = x * _FACTOR[u]
        if all(v is None for v in vals.values()) and not any(f"fila {n}" in e for e in errs):
            errs.append(f"fila {n}: sin ninguna distancia")
        mod = str(r.get("modelo") or "").strip() or None
        out.append(ResultadoConsecuencia(escenario=esc, procedencia="PENDIENTE", archivo=ruta.name, modelo=mod, **{
            k: v for k, v in vals.items()}))
    if errs:
        raise ErrorResultados("; ".join(errs))
    return out


def importar(exp: Expediente, ruta: str | Path, persona: str, confirmado: bool = False,
             software: str = "PHAST/EFFECTS") -> Expediente:
    """Guarda resultados validados. HITL 3: exige `confirmado=True` y quién los capturó."""
    if not persona or not persona.strip():
        raise ErrorResultados("HITL 3: indica la persona que corrió PHAST/EFFECTS")
    nuevos = validar(ruta, exp)
    if not confirmado:
        raise ErrorResultados("HITL 3: falta la confirmación humana de que estos resultados salen del software")
    prev = {r.escenario: r for r in exp.resultados_consecuencias}
    for r in nuevos:
        r.procedencia = f"{software}, capturado por {persona.strip()}"
        r.confirmado_hitl3, r.confirmado_por, r.fecha_confirmacion = True, persona.strip(), datetime.now()
        prev[r.escenario] = r
    exp.resultados_consecuencias = list(prev.values())
    return exp
