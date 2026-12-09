import pytest

from omega.expediente.unidades import Cantidad, Dimension, normalizar_unidad
from omega.ingesta.base import parse_cantidad, parse_numero
from omega.ingesta.coordenadas import geo_a_lambert_mx, geo_a_utm, utm_a_geo, zona_utm_de_lon


def test_conversiones_basicas():
    assert Cantidad(valor=60000, unidad="litros").a("m3") == pytest.approx(60)
    assert Cantidad(valor=1, unidad="kg/cm²").a("kPa") == pytest.approx(98.0665)
    assert Cantidad(valor=212, unidad="°F").a("°C") == pytest.approx(100)
    assert Cantidad(valor=0, unidad="°C").a("K") == pytest.approx(273.15)
    assert Cantidad(valor=1, unidad="ha").canonica() == 10_000
    assert Cantidad(valor=5, unidad="psig").dimension == Dimension.presion


def test_unidad_desconocida_y_dimension_incompatible():
    with pytest.raises(ValueError):
        normalizar_unidad("furlongs")
    with pytest.raises(ValueError):
        Cantidad(valor=1, unidad="kg").a("m3")


@pytest.mark.parametrize("texto,esperado", [("1,250.50", 1250.5), ("60,000", 60000), ("12,5", 12.5),
                                            ("1.250,5", 1250.5), ("2 000", 2000), ("sin número", None)])
def test_parse_numero(texto, esperado):
    assert parse_numero(texto) == esperado


def test_parse_cantidad_con_unidad_en_celda_o_columna():
    assert parse_cantidad("2,000.00 m²") == {"valor": 2000.0, "unidad": "m2"}
    assert parse_cantidad("60000", "L") == {"valor": 60000.0, "unidad": "L"}
    assert parse_cantidad("60000") is None  # sin unidad no se adivina


def test_utm_geo_ida_y_vuelta():
    lat, lon = utm_a_geo(580000, 2100000, 14, "N", "WGS84")
    e, n, zona, hem = geo_a_utm(lat, lon)
    assert (zona, hem) == (14, "N")
    assert e == pytest.approx(580000, abs=1e-3) and n == pytest.approx(2100000, abs=1e-3)
    assert zona_utm_de_lon(-99.13) == 14 and zona_utm_de_lon(-103.4) == 13


def test_lambert_mx_da_coordenadas_en_rango():
    x, y = geo_a_lambert_mx(19.43, -99.13)
    assert 2_500_000 < x < 3_000_000 and 500_000 < y < 1_500_000
