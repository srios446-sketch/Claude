"""Generación de escenarios (Guía ARSH §5.4.2.2) y exportación Excel para captura en PHAST/EFFECTS.

Peor caso = ruptura total del equipo de mayor inventario de cada sustancia; más probable = orificio
del 20 % del diámetro equivalente; alternos = orificio del 100 % (y ruptura total en recipientes).
Meteorología de la guía: 1.5 m/s, A-B de día y F de noche [F1 p. 29-30].
POR CONFIRMAR: plantilla de importación de PHAST (Studies/Equipment/Scenarios/Weathers/Parameters)
y la importación de EFFECTS (no hay manual público): por eso la hoja es de CAPTURA, no de importación.
"""
from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook, load_workbook

from omega.expediente.modelo import EscenarioRiesgo, Expediente

PC = "POR CONFIRMAR"
METEO = {"viento_m_s": 1.5, "estabilidad_dia": "A-B", "estabilidad_noche": "F",
         "temperatura_aire_c": PC, "humedad_relativa": PC, "rugosidad": PC}
UMBRALES = {"rad_kw_m2": (5.0, 1.4), "sobrepresion_psi": (1.0, 0.5), "toxico": ("IDLH", "TLV")}
MODELOS = "dardo, BLEVE, charco, flamazo, CVCE/UVCE (TNT 10 %), explosión física, nube tóxica"

COLUMNAS = [  # (clave, encabezado tipo Anexo 2 ASEA)
    ("id", "ID escenario"), ("tipo", "Tipo de escenario"), ("tag", "Equipo (TAG)"),
    ("sustancia", "Sustancia / mezcla (composición: POR CONFIRMAR)"), ("cas", "CAS"),
    ("estado_fisico", "Estado físico"), ("presion_kpa", "Presión de operación (kPa)"),
    ("temperatura_c", "Temperatura de operación (°C)"), ("inventario_kg", "Inventario liberable (kg)"),
    ("diametro_equivalente_mm", "Diámetro equivalente (mm)"), ("orificio_pct", "Orificio (% diámetro; vacío = ruptura total)"),
    ("diametro_orificio_mm", "Diámetro de fuga (mm)"), ("diametro_charco_m", "Diámetro de charco (m)"),
    ("tiempo_fuga_min", "Tiempo de fuga (min)"),
]
EXTRA = [("Altura y dirección de la descarga", PC), ("Software de Simulación", "PHAST o EFFECTS (lo captura una persona)"),
         ("Modelos a correr", MODELOS), ("Viento (m/s)", 1.5), ("Estabilidad día", "A-B"), ("Estabilidad noche", "F"),
         ("T aire / HR / rugosidad / dique", PC),
         ("Niveles de interés", "5 y 1.4 kW/m²; 1 y 0.5 psi; IDLH y TLV"),
         ("Formato de importación PHAST/EFFECTS", PC + " (plantilla instalada con el programa; captura manual)")]


def _inventario_kg(e, s) -> float | None:
    c = e.capacidad
    if c is None:
        return None
    if c.dimension.value == "masa":
        return c.canonica()
    return c.canonica() * s.densidad_kg_m3 if s and s.densidad_kg_m3 else None


def generar_escenarios(exp: Expediente, diametros_mm: dict[str, float] | None = None,
                       diametros_charco_m: dict[str, float] | None = None) -> list[EscenarioRiesgo]:
    """Lista de escenarios por equipo/sustancia. `diametros_mm[tag]` = diámetro equivalente (no está en el expediente)."""
    dm, dc = diametros_mm or {}, diametros_charco_m or {}
    filas = []
    for e in exp.equipos:
        s = exp.sustancia(e.sustancia) if e.sustancia else None
        if s is None:
            continue
        filas.append((e, s, _inventario_kg(e, s)))
    mayor: dict[str, str] = {}
    for e, s, inv in filas:
        k = s.clave()
        if k not in mayor or (inv or 0) > (next(i for x, _, i in filas if x.tag == mayor[k]) or 0):
            mayor[k] = e.tag
    out: list[EscenarioRiesgo] = []

    def mk(e, s, inv, tipo, pct, n):
        d = dm.get(e.tag)
        P = e.presion_operacion or s.presion_operacion
        T = e.temperatura_operacion or s.temperatura_operacion
        return EscenarioRiesgo(
            id=f"{e.tag}-{n}", tipo=tipo, tag=e.tag, sustancia=s.nombre or s.cas or "", cas=s.cas,
            estado_fisico=s.estado_fisico.value if s.estado_fisico else None,
            presion_kpa=P.a("kPa") if P else None, temperatura_c=T.a("°C") if T else None,
            inventario_kg=inv, diametro_equivalente_mm=d, orificio_pct=pct,
            diametro_orificio_mm=(d * pct / 100 if d and pct else None), diametro_charco_m=dc.get(e.tag))

    for e, s, inv in filas:
        if mayor[s.clave()] == e.tag:
            out.append(mk(e, s, inv, "peor_caso", None, "PC"))
        out.append(mk(e, s, inv, "mas_probable", 20.0, "MP20"))
        out.append(mk(e, s, inv, "alterno", 100.0, "AL100"))
    return out


def _v(x):
    return PC if x is None else x


def exportar_excel(escenarios: list[EscenarioRiesgo], ruta: str | Path) -> Path:
    """Hoja 'Resumen' (columnas tipo Anexo 2) y una hoja por escenario, para captura en PHAST/EFFECTS."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Resumen"
    ws.append([h for _, h in COLUMNAS] + [h for h, _ in EXTRA])
    for sc in escenarios:
        ws.append([_v(getattr(sc, k)) for k, _ in COLUMNAS] + [v for _, v in EXTRA])
    for sc in escenarios:
        w = wb.create_sheet(sc.id[:31])
        w.append(["Campo (Anexo 2 ASEA)", "Valor"])
        for k, h in COLUMNAS:
            w.append([h, _v(getattr(sc, k))])
        for h, v in EXTRA:
            w.append([h, v])
    ruta = Path(ruta)
    wb.save(ruta)
    return ruta


def leer_escenarios(ruta: str | Path) -> list[EscenarioRiesgo]:
    """Lee la hoja Resumen de un Excel exportado (round-trip). 'POR CONFIRMAR' -> None."""
    ws = load_workbook(ruta, read_only=True, data_only=True)["Resumen"]
    filas = list(ws.iter_rows(values_only=True))
    enc = {h: i for i, h in enumerate(filas[0])}
    out = []
    for f in filas[1:]:
        if not f or f[0] is None:
            continue
        d = {}
        for k, h in COLUMNAS:
            v = f[enc[h]]
            d[k] = None if v in (None, "", PC) else v
        d["tag"] = str(d["tag"])
        out.append(EscenarioRiesgo(**d))
    return out
