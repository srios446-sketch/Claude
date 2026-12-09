"""Extractor de KML/KMZ: polígono del predio. KML siempre es WGS84 lon,lat.
Además del polígono geográfico se deriva el UTM con pyproj (marcado como derivado)."""

from __future__ import annotations

import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

from omega.expediente.modelo import Fuente

from .base import Candidato, Extraccion
from .coordenadas import geo_a_utm, zona_utm_de_lon

CONF_KML = 0.95
CONF_DERIVADO = 0.85


def _leer_kml_bytes(ruta: Path) -> bytes:
    if ruta.suffix.lower() == ".kmz":
        with zipfile.ZipFile(ruta) as z:
            nombre = next((n for n in z.namelist() if n.lower().endswith(".kml")), None)
            if nombre is None:
                raise ValueError(f"{ruta.name}: KMZ sin archivo .kml")
            return z.read(nombre)
    return ruta.read_bytes()


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def extraer_kml(ruta: str | Path) -> Extraccion:
    ruta = Path(ruta)
    out = Extraccion()
    raiz = ET.fromstring(_leer_kml_bytes(ruta))
    anillos = []
    for pol in (e for e in raiz.iter() if _local(e.tag) == "Polygon"):
        for ob in (e for e in pol.iter() if _local(e.tag) == "outerBoundaryIs"):
            for c in (e for e in ob.iter() if _local(e.tag) == "coordinates"):
                pts = []
                for tupla in (c.text or "").split():
                    partes = tupla.split(",")
                    pts.append((float(partes[0]), float(partes[1])))
                anillos.append(pts)
    if not anillos:
        out.avisos.append(f"{ruta.name}: no contiene polígonos")
        return out
    if len(anillos) > 1:
        out.avisos.append(f"{ruta.name}: {len(anillos)} polígonos; se usa el primero (revisar)")
    pts = anillos[0]
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    f = Fuente(archivo=ruta.name, ubicacion="Polygon 1", extractor="kml", confianza=CONF_KML,
               texto_original=f"{len(pts) - 1} vértices")
    out.candidatos.append(Candidato("ubicacion.poligono_geo", {
        "datum": "WGS84", "vertices": [{"id": f"V{i + 1}" if i < len(pts) - 1 else "V1", "lat": lat, "lon": lon}
                                       for i, (lon, lat) in enumerate(pts)]}, f))
    zona = zona_utm_de_lon(pts[0][0])
    verts = []
    for i, (lon, lat) in enumerate(pts):
        e, n, _, hem = geo_a_utm(lat, lon, zona)
        verts.append({"id": f"V{i + 1}" if i < len(pts) - 1 else "V1", "este": round(e, 3), "norte": round(n, 3)})
    fd = Fuente(archivo=ruta.name, ubicacion="Polygon 1", extractor="kml→utm (pyproj, derivado)",
                confianza=CONF_DERIVADO)
    out.candidatos.append(Candidato("ubicacion.poligono_utm",
                                    {"zona": zona, "hemisferio": hem, "datum": "WGS84", "vertices": verts}, fd))
    return out
