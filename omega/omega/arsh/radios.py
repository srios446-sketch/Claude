"""Radios de afectación (Guía ARSH 2020, Tabla 31) a partir de resultados confirmados por HITL 3: KML, SHP e interacciones."""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

import shapefile
from pyproj import CRS, Geod, Transformer
from shapely.geometry import LineString, Point
from shapely.ops import transform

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


_A_LAMBERT = Transformer.from_crs(4326, 6372, always_xy=True).transform
_A_GEO = Transformer.from_crs(6372, 4326, always_xy=True).transform


def _linea(exp: Expediente, escenario: str):
    """Eje del ducto en Lambert (EPSG:6372) si el escenario es del ducto; None si no (círculo)."""
    d = exp.ducto
    if d is None or len(d.trazo) < 2:
        return None
    sc = next((e for e in exp.escenarios if e.id == escenario), None)
    if sc is None or sc.tag != d.nombre:
        return None
    return transform(_A_LAMBERT, LineString([(v.lon, v.lat) for v in d.trazo]))


def buffer_linea(linea, radio_m: float) -> list[tuple[float, float]]:
    """Anillo exterior (lat, lon) del buffer de la línea. atajo: el radio se mide en el plano Lambert (error < 0.1 % en México)."""
    return [(a, o) for o, a in transform(_A_GEO, linea.buffer(radio_m, quad_segs=16)).exterior.coords]


def exportar(exp: Expediente, carpeta, base: str = "radios") -> dict[str, Path]:
    rs = radios(exp)
    lineas = {r["escenario"]: _linea(exp, r["escenario"]) for r in rs}
    lat, lon = centro(exp) if any(v is None for v in lineas.values()) else (0.0, 0.0)
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    marcas = []
    shp = carpeta / f"{base}.shp"
    with shapefile.Writer(str(shp.with_suffix("")), shapeType=shapefile.POLYGON) as w:
        w.field("ESCENARIO", "C", 40)
        w.field("ZONA", "C", 20)
        w.field("RADIO_M", "N", 12, 2)
        for r in rs:
            ln = lineas[r["escenario"]]
            anillo = circulo(lat, lon, r["radio_m"]) if ln is None else buffer_linea(ln, r["radio_m"])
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
    rs = radios(exp)
    lineas = {r["escenario"]: _linea(exp, r["escenario"]) for r in rs}
    lat, lon = centro(exp) if any(v is None for v in lineas.values()) else (0.0, 0.0)
    out = []
    for r in rs:
        ln = lineas[r["escenario"]]
        for rec in exp.receptores:
            if rec.lat is not None and rec.lon is not None:
                d = (GEOD.inv(lon, lat, rec.lon, rec.lat)[2] if ln is None
                     else ln.distance(Point(*_A_LAMBERT(rec.lon, rec.lat))))
            else:
                d = rec.distancia_m
            dentro = "SIN UBICACION" if d is None else "si" if d <= r["radio_m"] else "no"
            out.append({**r, "receptor": rec.nombre, "tipo": rec.tipo.value if rec.tipo else "", "distancia_m": d,
                        "dentro": dentro, "poblacion": rec.poblacion})
    return out
