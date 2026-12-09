"""Conversión UTM <-> geográficas (y Lambert MX) con pyproj.

Datums soportados: WGS84, ITRF2008 (GRS80; se trata como coincidente con
WGS84 a nivel submétrico), NAD83 y NAD27. NAD27 depende de las mallas de
transformación instaladas en PROJ: sin ellas el desplazamiento es aproximado
(POR CONFIRMAR antes de usarlo en un entregable).
"""

from __future__ import annotations

from functools import lru_cache

from pyproj import CRS, Transformer

_DATUM_GEO = {
    "WGS84": "EPSG:4326",
    "ITRF2008": "EPSG:6365",  # México ITRF2008 geográficas
    "NAD83": "EPSG:4269",
    "NAD27": "EPSG:4267",
}


def _datum(d: str) -> str:
    d = d.upper().replace(" ", "").replace("-", "")
    if d not in _DATUM_GEO:
        raise ValueError(f"datum no soportado: {d}")
    return d


def crs_geo(datum: str) -> CRS:
    return CRS.from_user_input(_DATUM_GEO[_datum(datum)])


def crs_utm(zona: int, hemisferio: str = "N", datum: str = "WGS84") -> CRS:
    if not 1 <= zona <= 60:
        raise ValueError("zona UTM fuera de 1..60")
    d = _datum(datum)
    sur = " +south" if hemisferio.upper() == "S" else ""
    if d in ("WGS84", "ITRF2008"):
        ell = "+ellps=WGS84 +towgs84=0,0,0" if d == "WGS84" else "+ellps=GRS80 +towgs84=0,0,0"
    elif d == "NAD83":
        ell = "+datum=NAD83"
    else:
        ell = "+datum=NAD27"
    return CRS.from_proj4(f"+proj=utm +zone={zona}{sur} {ell} +units=m +no_defs")


@lru_cache(maxsize=64)
def _tr(origen: str, destino: str) -> Transformer:
    return Transformer.from_crs(CRS.from_user_input(origen), CRS.from_user_input(destino), always_xy=True)


def zona_utm_de_lon(lon: float) -> int:
    return int((lon + 180) // 6) + 1


def geo_a_utm(lat: float, lon: float, zona: int | None = None, datum_geo: str = "WGS84",
              datum_utm: str = "WGS84") -> tuple[float, float, int, str]:
    """Devuelve (este, norte, zona, hemisferio)."""
    zona = zona or zona_utm_de_lon(lon)
    hem = "N" if lat >= 0 else "S"
    t = _tr(crs_geo(datum_geo).to_wkt(), crs_utm(zona, hem, datum_utm).to_wkt())
    e, n = t.transform(lon, lat)
    return e, n, zona, hem


def utm_a_geo(este: float, norte: float, zona: int, hemisferio: str = "N",
              datum_utm: str = "WGS84", datum_geo: str = "WGS84") -> tuple[float, float]:
    """Devuelve (lat, lon)."""
    t = _tr(crs_utm(zona, hemisferio, datum_utm).to_wkt(), crs_geo(datum_geo).to_wkt())
    lon, lat = t.transform(este, norte)
    return lat, lon


def geo_a_wgs84(lat: float, lon: float, datum: str = "WGS84") -> tuple[float, float]:
    """(lat, lon) en `datum` -> (lat, lon) WGS84. ITRF2008 se trata como WGS84 (ver nota del módulo)."""
    if _datum(datum) in ("WGS84", "ITRF2008"):
        return lat, lon
    lo, la = _tr(crs_geo(datum).to_wkt(), "EPSG:4326").transform(lon, lat)
    return la, lo


def geo_a_lambert_mx(lat: float, lon: float) -> tuple[float, float]:
    """Cónica Conforme de Lambert de México ITRF2008 (EPSG:6372), la que pide la guía MIA."""
    t = _tr("EPSG:4326", "EPSG:6372")
    return t.transform(lon, lat)
