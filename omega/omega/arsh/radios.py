"""Radios de afectación (Guía ARSH 2020, Tabla 31) a partir de resultados confirmados por HITL 3: KML, SHP e interacciones."""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

import shapefile
from pyproj import CRS, Geod

from omega.expediente.modelo import Expediente
from omega.ingesta.coordenadas import geo_a_lambert_mx
from omega.mia.exportar import vertices_geo

GEOD = Geod(ellps="WGS84")
# Tabla 31: alto riesgo = IDLH, 5 kW/m2, 1 psi; amortiguamiento = TLV, 1.4 kW/m2, 0.5 psi
_ZONAS = {"alto_riesgo": ("rad_5_kw_m2_m", "sob_1_psi_m", "idlh_m"),
          "amortiguamiento": ("rad_1_4_kw_m2_m", "sob_0_5_psi_m", "tlv_m")}


class SinResultadosConfirmados(ValueError):
    pass


def centro(exp: Expediente) -> tuple[float, float]:
    """(lat, lon). atajo: centroide del polígono del proyecto; el Equipo del modelo no trae coordenada, usar la del equipo cuando exista."""
    v = vertices_geo(exp)
    if not v:
        raise SinResultadosConfirmados("el expediente no tiene polígono ni coordenada para centrar los radios")
    pts = v[:-1] or v
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


def radios(exp: Expediente) -> list[dict]:
    """Un dict por escenario y zona: {escenario, zona, radio_m, criterio}. Falla sin resultados confirmados (HITL 3)."""
    ok = [r for r in exp.resultados_consecuencias if r.confirmado_hitl3]
    if not ok:
        raise SinResultadosConfirmados("no hay resultados de consecuencias confirmados por HITL 3; "
                                       "importa PHAST/EFFECTS con `omega resultados importar` (no se inventan radios)")
    out = []
    for r in ok:
        for zona, campos in _ZONAS.items():
            vals = {c: getattr(r, c) for c in campos if getattr(r, c) is not None}
            if vals:
                c, m = max(vals.items(), key=lambda kv: kv[1])
                out.append({"escenario": r.escenario, "zona": zona, "radio_m": m, "criterio": c})
    return out


def circulo(lat: float, lon: float, radio_m: float, n: int = 72) -> list[tuple[float, float]]:
    """Anillo cerrado (lat, lon), geodésico, en sentido horario (acimut creciente)."""
    pts = []
    for i in range(n):
        lo, la, _ = GEOD.fwd(lon, lat, i * 360 / n, radio_m)
        pts.append((la, lo))
    return pts + pts[:1]


def exportar(exp: Expediente, carpeta, base: str = "radios") -> dict[str, Path]:
    lat, lon = centro(exp)
    rs = radios(exp)
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    marcas = []
    shp = carpeta / f"{base}.shp"
    with shapefile.Writer(str(shp.with_suffix("")), shapeType=shapefile.POLYGON) as w:
        w.field("ESCENARIO", "C", 40)
        w.field("ZONA", "C", 20)
        w.field("RADIO_M", "N", 12, 2)
        for r in rs:
            anillo = circulo(lat, lon, r["radio_m"])
            lam = [geo_a_lambert_mx(a, o) for a, o in anillo][::-1]  # horario en plano
            w.poly([lam])
            w.record(r["escenario"][:40], r["zona"], r["radio_m"])
            coords = " ".join(f"{o:.8f},{a:.8f},0" for a, o in anillo)
            marcas.append(f"<Placemark><name>{escape(r['escenario'])} · {r['zona']} · {r['radio_m']:.1f} m</name>"
                          f"<Polygon><outerBoundaryIs><LinearRing><coordinates>{coords}</coordinates></LinearRing>"
                          "</outerBoundaryIs></Polygon></Placemark>")
    shp.with_suffix(".prj").write_text(CRS.from_epsg(6372).to_wkt(version="WKT1_ESRI"), encoding="utf-8")
    kml = carpeta / f"{base}.kml"
    kml.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document>'
                   f"<name>Radios {escape(exp.proyecto.nombre or '')}</name>{''.join(marcas)}</Document></kml>\n", encoding="utf-8")
    return {"shp": shp, "kml": kml}


def interacciones(exp: Expediente) -> list[dict] | None:
    """Receptores (vecinos, cuerpos de agua, etc.) dentro de cada radio. None si el expediente no trae receptores (HITL).
    Receptor sin lat/lon usa su distancia_m al predio; sin ninguno de los dos queda 'SIN UBICACION' (HITL)."""
    if not exp.receptores:
        return None
    lat, lon = centro(exp)
    out = []
    for r in radios(exp):
        for rec in exp.receptores:
            if rec.lat is not None and rec.lon is not None:
                d = GEOD.inv(lon, lat, rec.lon, rec.lat)[2]
            else:
                d = rec.distancia_m
            dentro = "SIN UBICACION" if d is None else "si" if d <= r["radio_m"] else "no"
            out.append({**r, "receptor": rec.nombre, "tipo": rec.tipo.value if rec.tipo else "", "distancia_m": d,
                        "dentro": dentro, "poblacion": rec.poblacion})
    return out
