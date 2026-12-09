"""Exporta el polígono del proyecto a SHP (Lambert, EPSG:6372) y KML (WGS84)."""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

import shapefile
from pyproj import CRS

from omega.expediente.modelo import Expediente
from omega.ingesta.coordenadas import geo_a_lambert_mx, utm_a_geo

# atajo: la conversión a Lambert parte de WGS84 (geo_a_lambert_mx); si el polígono del expediente
# está en otro datum la diferencia es submétrica para ITRF2008 y mayor para NAD27, revisar antes de ingresar.


def vertices_geo(exp: Expediente) -> list[tuple[float, float]]:
    """(lat, lon) del anillo cerrado; usa geográficas y, si no hay, convierte las UTM."""
    u = exp.ubicacion
    if u.poligono_geo:
        return [(v.lat, v.lon) for v in u.poligono_geo.vertices]
    if u.poligono_utm:
        p = u.poligono_utm
        return [utm_a_geo(v.este, v.norte, p.zona, p.hemisferio, p.datum.value) for v in p.vertices]
    return []


def vertices_lambert(exp: Expediente) -> list[tuple[float, float]]:
    return [geo_a_lambert_mx(lat, lon) for lat, lon in vertices_geo(exp)]


def exportar_poligono(exp: Expediente, carpeta, base: str) -> dict[str, Path]:
    geo = vertices_geo(exp)
    if not geo:
        raise ValueError("el expediente no tiene polígono (geográficas ni UTM)")
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    nombre = exp.proyecto.nombre or base
    lam = vertices_lambert(exp)
    if shapefile.signed_area(lam) > 0:  # el anillo exterior del SHP va en sentido horario
        lam = lam[::-1]
    shp = carpeta / f"{base}.shp"
    with shapefile.Writer(str(shp.with_suffix("")), shapeType=shapefile.POLYGON) as w:
        w.field("NOMBRE", "C", 80)
        w.poly([lam])
        w.record(nombre[:80])
    shp.with_suffix(".prj").write_text(CRS.from_epsg(6372).to_wkt(version="WKT1_ESRI"), encoding="utf-8")
    coords = " ".join(f"{lon:.8f},{lat:.8f},0" for lat, lon in geo)
    kml = carpeta / f"{base}.kml"
    kml.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document>'
        f"<name>{escape(nombre)}</name><Placemark><name>{escape(nombre)}</name><Polygon><outerBoundaryIs>"
        f"<LinearRing><coordinates>{coords}</coordinates></LinearRing></outerBoundaryIs></Polygon>"
        "</Placemark></Document></kml>\n", encoding="utf-8")
    return {"shp": shp, "kml": kml}
