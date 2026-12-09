"""Extractor de Shapefile simple (un polígono) con pyshp; CRS desde el .prj con pyproj."""

from __future__ import annotations

from pathlib import Path

import shapefile
from pyproj import CRS

from omega.expediente.modelo import Fuente

from .base import Candidato, Extraccion


def _datum_de(crs: CRS) -> str | None:
    nombre = (crs.datum.name if crs.datum else "").upper().replace(" ", "").replace("_", "")
    for clave, d in (("ITRF2008", "ITRF2008"), ("ITRF92", "ITRF2008"), ("WGS84", "WGS84"),
                     ("WORLDGEODETICSYSTEM1984", "WGS84"), ("NORTHAMERICANDATUM1983", "NAD83"),
                     ("NAD83", "NAD83"), ("NORTHAMERICANDATUM1927", "NAD27"), ("NAD27", "NAD27")):
        if clave in nombre:
            return d
    return None


def extraer_shp(ruta: str | Path) -> Extraccion:
    ruta = Path(ruta)
    out = Extraccion()
    prj = ruta.with_suffix(".prj")
    if not prj.exists():
        out.avisos.append(f"{ruta.name}: sin .prj; no se conoce el sistema de coordenadas, no se usa")
        return out
    crs = CRS.from_wkt(prj.read_text())
    datum = _datum_de(crs)
    if datum is None:
        out.avisos.append(f"{ruta.name}: datum no reconocido ({crs.datum.name if crs.datum else '?'})")
        return out
    with shapefile.Reader(str(ruta)) as r:
        poligonos = [s for s in r.shapes() if s.shapeType in (shapefile.POLYGON, shapefile.POLYGONZ, shapefile.POLYGONM)]
    if not poligonos:
        out.avisos.append(f"{ruta.name}: sin polígonos")
        return out
    if len(poligonos) > 1:
        out.avisos.append(f"{ruta.name}: {len(poligonos)} polígonos; se usa el primero (revisar)")
    s = poligonos[0]
    fin = s.parts[1] if len(s.parts) > 1 else len(s.points)
    pts = [tuple(p[:2]) for p in s.points[:fin]]
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    f = Fuente(archivo=ruta.name, ubicacion="shape 0", extractor="pyshp", confianza=0.95,
               texto_original=f"{len(pts) - 1} vértices, CRS {crs.name}")
    ids = [f"V{i + 1}" for i in range(len(pts) - 1)] + ["V1"]
    if crs.is_geographic:
        out.candidatos.append(Candidato("ubicacion.poligono_geo", {
            "datum": datum, "vertices": [{"id": i, "lat": y, "lon": x} for i, (x, y) in zip(ids, pts)]}, f))
    elif crs.utm_zone:
        zona, hem = int(crs.utm_zone[:-1]), crs.utm_zone[-1].upper()
        out.candidatos.append(Candidato("ubicacion.poligono_utm", {
            "zona": zona, "hemisferio": hem, "datum": datum,
            "vertices": [{"id": i, "este": x, "norte": y} for i, (x, y) in zip(ids, pts)]}, f))
    else:
        out.avisos.append(f"{ruta.name}: proyección {crs.name} no soportada (solo UTM o geográficas)")
    return out
