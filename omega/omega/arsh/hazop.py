"""HAZOP: plantilla .xlsx, importación estricta (HITL 2) y paso de desviaciones altas a EscenarioRiesgo."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

from omega.expediente.modelo import EscenarioRiesgo, Expediente, FilaHazop

COLUMNAS = ["nodo", "desviacion", "causa", "consecuencia", "salvaguardas", "frecuencia", "severidad", "riesgo", "recomendacion",
            "parametro", "palabra_guia", "origen"]
_OBLIG = ["nodo", "desviacion", "causa", "consecuencia"]
_COLOR = {"bajo": "C6EFCE", "medio": "FFEB9C", "alto": "F4B183", "critico": "FF7C80"}


class ErrorHazop(ValueError):
    pass


def escalas(ruta: str | Path | None = None) -> dict:
    """Escalas editables; `ruta` permite usar un JSON propio con la misma forma."""
    return json.loads(Path(ruta or Path(__file__).with_name("escalas.json")).read_text(encoding="utf-8"))


def nivel(f: int, s: int, esc: dict) -> str:
    r, n = f * s, esc["niveles"]
    return "bajo" if r <= n["bajo_max"] else "medio" if r <= n["medio_max"] else "alto" if r <= n["alto_max"] else "critico"


def plantilla(exp: Expediente, ruta: str | Path, esc: dict | None = None, filas: list[FilaHazop] | None = None) -> Path:
    esc = esc or escalas()
    wb = Workbook()
    ws = wb.active
    ws.title = "HAZOP"
    ws.append(COLUMNAS)
    for c in ws[1]:
        c.font = Font(bold=True)
    nodos = exp.nodos or []
    for f in filas or []:
        ws.append([f.nodo, f.desviacion, f.causa, f.consecuencia, f.salvaguardas, f.frecuencia, f.severidad, None,
                   f.recomendacion, f.parametro, f.palabra_guia, f.origen])
    for r in range(2, 202):  # fórmula de riesgo; la importación la recalcula, no confía en ella
        ws.cell(r, 8, f'=IF(AND(ISNUMBER(F{r}),ISNUMBER(G{r})),F{r}*G{r},"")')
    ws2 = wb.create_sheet("Nodos")
    ws2.append(["nodo", "descripcion", "dti", "equipos"])
    for n in nodos:
        ws2.append([n.id, n.descripcion, n.dti, ", ".join(n.equipos)])
    ws3 = wb.create_sheet("Escalas")
    ws3.append(["", "Estado", esc["estado"]])
    for k in ("frecuencia", "severidad"):
        for i, t in esc[k].items():
            ws3.append([k, int(i), t])
    n_ = len(esc["frecuencia"])
    ws4 = wb.create_sheet("Matriz")
    ws4.append(["frecuencia \\ severidad"] + list(range(1, n_ + 1)))
    for f in range(1, n_ + 1):
        ws4.append([f] + [f * s for s in range(1, n_ + 1)])
        for s in range(1, n_ + 1):
            lv = nivel(f, s, esc)
            ws4.cell(f + 1, s + 1).fill = PatternFill("solid", fgColor=_COLOR[lv])
    ws4.append([])
    ws4.append(["Regiones (POR CONFIRMAR): " + "; ".join(f"{k} = {v}" for k, v in esc["regiones"].items())])
    ruta = Path(ruta)
    wb.save(ruta)
    return ruta


def validar(ruta: str | Path, exp: Expediente, esc: dict | None = None) -> list[FilaHazop]:
    esc = esc or escalas()
    ruta = Path(ruta)
    if ruta.suffix.lower() not in (".xlsx", ".xlsm"):
        raise ErrorHazop(f"formato no soportado: {ruta.suffix} (usa .xlsx)")
    wb = load_workbook(ruta, read_only=True, data_only=True)
    if "HAZOP" not in wb.sheetnames:
        raise ErrorHazop("falta la hoja 'HAZOP'")
    filas = list(wb["HAZOP"].iter_rows(values_only=True))
    enc = [str(c).strip() if c is not None else "" for c in (filas[0] if filas else [])]
    if enc != COLUMNAS:
        raise ErrorHazop(f"columnas inválidas. Esperadas, en orden: {COLUMNAS}; recibidas: {enc}")
    nodos = {n.id for n in exp.nodos}
    errs, out = [], []
    for n, r in enumerate(filas[1:], start=2):
        d = dict(zip(COLUMNAS, tuple(r) + (None,) * len(COLUMNAS)))
        if all(d[c] in (None, "") for c in COLUMNAS if c != "riesgo"):
            continue
        txt = {c: str(d[c]).strip() if d[c] not in (None, "") else None for c in COLUMNAS}
        for c in _OBLIG:
            if not txt[c]:
                errs.append(f"fila {n}: {c} vacío")
        if txt["nodo"] and txt["nodo"] not in nodos:
            errs.append(f"fila {n}: nodo {txt['nodo']!r} no está en el expediente")
        ok = True
        for c, k in (("frecuencia", "frecuencia"), ("severidad", "severidad")):
            try:
                v = float(d[c])
                assert v == int(v) and str(int(v)) in esc[k]
                txt[c] = int(v)
            except (TypeError, ValueError, AssertionError):
                errs.append(f"fila {n}: {c}={d[c]!r} fuera de la escala {sorted(esc[k])}")
                ok = False
        if not ok or not all(txt[c] for c in _OBLIG):
            continue
        if nivel(txt["frecuencia"], txt["severidad"], esc) in esc["escenario_desde"] and not txt["recomendacion"]:
            errs.append(f"fila {n}: riesgo alto/crítico exige recomendación")
        out.append(FilaHazop(**{c: txt[c] for c in COLUMNAS if c != "riesgo"}))
    if not out and not errs:
        errs.append("la hoja HAZOP no tiene filas")
    if errs:
        raise ErrorHazop("; ".join(errs))
    return out


def importar(exp: Expediente, ruta: str | Path, persona: str, confirmado: bool = False,
             esc: dict | None = None) -> Expediente:
    """HITL 2: exige `confirmado=True` y la persona que facilitó la sesión. Reemplaza el HAZOP previo."""
    if not persona or not persona.strip():
        raise ErrorHazop("HITL 2: indica la persona que facilitó la sesión HAZOP")
    filas = validar(ruta, exp, esc)
    if not confirmado:
        raise ErrorHazop("HITL 2: falta la confirmación humana de que esta tabla sale de la sesión HAZOP")
    for f in filas:
        f.confirmado_por, f.fecha_confirmacion = persona.strip(), datetime.now()
    exp.hazop = filas
    exp.escenarios = [e for e in exp.escenarios if not e.id.startswith("HZ-")] + escenarios_de_hazop(exp, esc)
    return exp


def escenarios_de_hazop(exp: Expediente, esc: dict | None = None) -> list[EscenarioRiesgo]:
    """Desviaciones con riesgo alto o crítico -> EscenarioRiesgo 'alterno' sobre el primer equipo del nodo."""
    esc = esc or escalas()
    nodos = {n.id: n for n in exp.nodos}
    out, errs = [], []
    for i, f in enumerate(exp.hazop, start=1):
        if nivel(f.frecuencia, f.severidad, esc) not in esc["escenario_desde"]:
            continue
        eq = next((e for e in exp.equipos if e.tag in nodos[f.nodo].equipos), None)
        if eq is None or not eq.sustancia:
            errs.append(f"nodo {f.nodo}: sin equipo con sustancia en el expediente (no se puede crear el escenario)")
            continue
        s = next((x for x in exp.sustancias if eq.sustancia in (x.nombre, x.cas)), None)
        out.append(EscenarioRiesgo(id=f"HZ-{f.nodo}-{i}", tipo="alterno", tag=eq.tag, sustancia=eq.sustancia,
                                   cas=s.cas if s else None, estado_fisico=s.estado_fisico.value if s and s.estado_fisico else None))
    if errs:
        raise ErrorHazop("; ".join(errs))
    return out
