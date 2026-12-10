"""Generación de escenarios (Guía ARSH §5.4.2.2) y exportación Excel para captura en PHAST/EFFECTS.

Peor caso = ruptura total del equipo de mayor inventario de cada sustancia; más probable = orificio
del 20 % del diámetro equivalente; alternos = orificio del 100 % (y ruptura total en recipientes).
Meteorología de la guía: 1.5 m/s, A-B de día y F de noche [F1 p. 29-30].
POR CONFIRMAR: plantilla de importación de PHAST (Studies/Equipment/Scenarios/Weathers/Parameters)
y la importación de EFFECTS (no hay manual público): por eso la hoja es de CAPTURA, no de importación.
"""
from __future__ import annotations

import math
from pathlib import Path

from openpyxl import Workbook, load_workbook

from omega.expediente.modelo import EscenarioRiesgo, Expediente
from omega.expediente.unidades import Cantidad

PC = "POR CONFIRMAR"
METEO = {"viento_m_s": 1.5, "estabilidad_dia": "A-B", "estabilidad_noche": "F",
         "temperatura_aire_c": PC, "humedad_relativa": PC, "rugosidad": PC}
UMBRALES = {"rad_kw_m2": (5.0, 1.4), "sobrepresion_psi": (1.0, 0.5), "toxico": ("IDLH", "TLV")}
MODELOS = "dardo, BLEVE, charco, flamazo, CVCE/UVCE (TNT 10 %), explosión física, nube tóxica"

# El modelo interno sigue en kPa, mm y min; solo se convierte al exportar e importar (unidades.py).
COLUMNAS = [  # (clave, encabezado tipo Anexo 2 ASEA)
    ("id", "Clave"), ("tipo", "Tipo de escenario"), ("sustancia", "Sustancia / mezcla"),
    ("estado_fisico", "Estado físico"), ("presion_kpa", "Presión de operación (bar)"),
    ("temperatura_c", "Temperatura de operación (°C)"), ("inventario_kg", "Inventario fugado (kg)"),
    ("diametro_orificio_mm", "Diámetro de fuga (cm)"), ("tiempo_fuga_min", "Tiempo de fuga (s)"),
    ("composicion", "Composición"), ("lfl_ufl", "LFL / UFL"), ("idlh_tlv", "IDLH / TLV"),
    ("tipo_recipiente", "Tipo de recipiente"), ("tipo_fuga", "Tipo de fuga"), ("direccion_fuga", "Dirección de la fuga"),
    ("tasa_fuga_kg_s", "Tasa de fuga (kg/s)"), ("dique", "Dique"), ("presion_vapor_mmhg", "Presión de vapor (mmHg)"),
]
AUX = [("id", "Clave"), ("tag", "Equipo (TAG)"), ("cas", "CAS"), ("diametro_equivalente_mm", "Diámetro equivalente (mm)"),
       ("orificio_pct", "Orificio (% diámetro; vacío = ruptura total)"), ("diametro_charco_m", "Diámetro de charco (m)")]
EXTRA = [("Altura y dirección de la descarga", PC), ("Software de Simulación", "PHAST o EFFECTS (lo captura una persona)"),
         ("Modelos a correr", MODELOS), ("Viento (m/s)", 1.5), ("Estabilidad día", "A-B"), ("Estabilidad noche", "F"),
         ("T aire / HR / rugosidad", PC),
         ("Niveles de interés", "5 y 1.4 kW/m²; 1 y 0.5 psi; IDLH y TLV"),
         ("Formato de importación PHAST/EFFECTS", PC + " (plantilla instalada con el programa; captura manual)")]


def _inventario_kg(e, s) -> float | None:
    c = e.capacidad
    if c is None:
        return None
    if c.dimension.value == "masa":
        return c.canonica()
    return c.canonica() * s.densidad_kg_m3 if s and s.densidad_kg_m3 else None


def _escenarios_ducto(exp: Expediente) -> list[EscenarioRiesgo]:
    """Ducto (Guía ARSH 5.4.2.2 a): peor caso = ruptura total del tramo de mayor longitud entre válvulas de seccionamiento,
    con el inventario atrapado entre ellas; más probable = orificio 20 % del diámetro; alterno = orificio 100 %.
    atajo: densidad del expediente (en gas, a condiciones de operación); sin ella el inventario queda vacío (faltante)."""
    d = exp.ducto
    if d is None or not d.tramos():
        return []
    s = exp.sustancia(d.sustancia) if d.sustancia else None
    k0, k1 = max(d.tramos(), key=lambda t: t[1] - t[0])
    di = d.diametro_in * 25.4 if d.diametro_in else None   # mm
    inv = None
    if di and s and s.densidad_kg_m3:
        interior_m = (di - 2 * (d.espesor_in or 0) * 25.4) / 1000
        inv = math.pi / 4 * interior_m ** 2 * (k1 - k0) * 1000 * s.densidad_kg_m3
    P = d.presion_operacion or (s.presion_operacion if s else None)
    T = s.temperatura_operacion if s else None

    def mk(tipo, pct, n):
        return EscenarioRiesgo(
            id=f"{d.nombre}-{n}", tipo=tipo, tag=d.nombre, sustancia=(s.nombre or s.cas) if s else "", cas=s.cas if s else None,
            estado_fisico=s.estado_fisico.value if s and s.estado_fisico else None,
            presion_kpa=P.a("kPa") if P else None, temperatura_c=T.a("°C") if T else None, inventario_kg=inv,
            diametro_equivalente_mm=di, orificio_pct=pct, diametro_orificio_mm=(di * pct / 100 if di and pct else None))

    return [mk("peor_caso", None, "PC"), mk("mas_probable", 20.0, "MP20"), mk("alterno", 100.0, "AL100")]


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
    return out + _escenarios_ducto(exp)


def _salida(k, v):
    """Valor interno -> unidad de la guía (bar, cm, s); vacío si no hay dato."""
    if v is None:
        return None
    if k == "presion_kpa":
        return round(Cantidad(valor=v, unidad="kPa").a("bar"), 9)
    if k == "diametro_orificio_mm":
        return round(Cantidad(valor=v, unidad="mm").a("cm"), 9)
    if k == "tiempo_fuga_min":
        return round(v * 60, 9)
    return v


def _interno(k, v):
    if v in (None, "", PC):
        return None
    if k == "presion_kpa":
        return round(Cantidad(valor=v, unidad="bar").a("kPa"), 9)
    if k == "diametro_orificio_mm":
        return round(Cantidad(valor=v, unidad="cm").a("mm"), 9)
    if k == "tiempo_fuga_min":
        return round(v / 60, 9)
    return v


def faltantes_anexo2(escenarios: list[EscenarioRiesgo]) -> dict[str, list[str]]:
    """Campo del Anexo 2 -> ids de escenario donde está vacío (no se inventa ningún valor)."""
    out = {h: [sc.id for sc in escenarios if getattr(sc, k) is None] for k, h in COLUMNAS}
    return {h: ids for h, ids in out.items() if ids}


def exportar_excel(escenarios: list[EscenarioRiesgo], ruta: str | Path) -> Path:
    """Hoja 'Resumen' (Anexo 2, unidades de la guía), hoja 'Auxiliar' (datos internos) y una hoja por escenario."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Resumen"
    ws.append([h for _, h in COLUMNAS] + [h for h, _ in EXTRA])
    for sc in escenarios:
        ws.append([_salida(k, getattr(sc, k)) for k, _ in COLUMNAS] + [v for _, v in EXTRA])
    aux = wb.create_sheet("Auxiliar")
    aux.append([h for _, h in AUX])
    for sc in escenarios:
        aux.append([getattr(sc, k) for k, _ in AUX])
    for sc in escenarios:
        w = wb.create_sheet(sc.id[:31])
        w.append(["Campo (Anexo 2 ASEA)", "Valor"])
        for k, h in COLUMNAS:
            w.append([h, _salida(k, getattr(sc, k))])
        for h, v in EXTRA:
            w.append([h, v])
    ruta = Path(ruta)
    wb.save(ruta)
    return ruta


def leer_escenarios(ruta: str | Path) -> list[EscenarioRiesgo]:
    """Lee 'Resumen' y 'Auxiliar' de un Excel exportado (round-trip) y vuelve a las unidades internas."""
    wb = load_workbook(ruta, read_only=True, data_only=True)
    filas = list(wb["Resumen"].iter_rows(values_only=True))
    enc = {h: i for i, h in enumerate(filas[0])}
    af = list(wb["Auxiliar"].iter_rows(values_only=True))
    aenc = {h: i for i, h in enumerate(af[0])}
    aux = {r[aenc["Clave"]]: {k: (None if r[aenc[h]] in (None, "", PC) else r[aenc[h]]) for k, h in AUX if k != "id"}
           for r in af[1:] if r and r[0] is not None}
    out = []
    for f in filas[1:]:
        if not f or f[0] is None:
            continue
        d = {k: _interno(k, f[enc[h]]) for k, h in COLUMNAS}
        d.update(aux[d["id"]])
        d["tag"] = str(d["tag"])
        out.append(EscenarioRiesgo(**d))
    return out
