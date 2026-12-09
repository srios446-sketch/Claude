"""Unidades y cantidades con dimensión verificable.

Cada cantidad del expediente se guarda como {valor, unidad}. La unidad debe
pertenecer a la dimensión que exige el campo (presión, masa, área...), así se
evita mezclar kg con m³ o kg/cm² con psi sin convertir.
Unidades canónicas: kg, m3, kPa, °C, m2, m.
Nota: la presión no distingue manométrica/absoluta; se asume manométrica
(POR CONFIRMAR convención por proyecto).
"""

from __future__ import annotations

import re
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, field_validator


class Dimension(StrEnum):
    masa = "masa"
    volumen = "volumen"
    presion = "presion"
    temperatura = "temperatura"
    area = "area"
    longitud = "longitud"


# unidad -> (dimension, factor, offset): canónica = valor * factor + offset
UNIDADES: dict[str, tuple[Dimension, float, float]] = {
    "kg": (Dimension.masa, 1.0, 0.0),
    "g": (Dimension.masa, 1e-3, 0.0),
    "t": (Dimension.masa, 1000.0, 0.0),
    "lb": (Dimension.masa, 0.45359237, 0.0),
    "m3": (Dimension.volumen, 1.0, 0.0),
    "L": (Dimension.volumen, 1e-3, 0.0),
    "bbl": (Dimension.volumen, 0.158987294928, 0.0),
    "gal": (Dimension.volumen, 0.003785411784, 0.0),
    "kPa": (Dimension.presion, 1.0, 0.0),
    "Pa": (Dimension.presion, 1e-3, 0.0),
    "MPa": (Dimension.presion, 1000.0, 0.0),
    "bar": (Dimension.presion, 100.0, 0.0),
    "psi": (Dimension.presion, 6.894757293168, 0.0),
    "kgf/cm2": (Dimension.presion, 98.0665, 0.0),
    "°C": (Dimension.temperatura, 1.0, 0.0),
    "K": (Dimension.temperatura, 1.0, -273.15),
    "°F": (Dimension.temperatura, 5.0 / 9.0, -32.0 * 5.0 / 9.0),
    "m2": (Dimension.area, 1.0, 0.0),
    "ha": (Dimension.area, 10_000.0, 0.0),
    "km2": (Dimension.area, 1e6, 0.0),
    "m": (Dimension.longitud, 1.0, 0.0),
    "km": (Dimension.longitud, 1000.0, 0.0),
    "in": (Dimension.longitud, 0.0254, 0.0),
    "cm": (Dimension.longitud, 0.01, 0.0),
    "mm": (Dimension.longitud, 0.001, 0.0),
}

CANONICA = {
    Dimension.masa: "kg",
    Dimension.volumen: "m3",
    Dimension.presion: "kPa",
    Dimension.temperatura: "°C",
    Dimension.area: "m2",
    Dimension.longitud: "m",
}

_ALIAS = {
    "m²": "m2", "m^2": "m2", "mts2": "m2", "metros cuadrados": "m2",
    "m³": "m3", "m^3": "m3", "metros cubicos": "m3", "metros cúbicos": "m3",
    "l": "L", "lt": "L", "lts": "L", "litros": "L", "litro": "L",
    "kgs": "kg", "kilogramos": "kg", "ton": "t", "tons": "t", "toneladas": "t",
    "psig": "psi", "psia": "psi", "lb/in2": "psi",
    "kg/cm2": "kgf/cm2", "kg/cm²": "kgf/cm2", "kgf/cm²": "kgf/cm2",
    "kg/cm2 man": "kgf/cm2", "kpa": "kPa", "mpa": "MPa", "pa": "Pa",
    "°c": "°C", "c": "°C", "ºc": "°C", "grados c": "°C",
    "°f": "°F", "f": "°F", "ºf": "°F", "k": "K",
    "hectareas": "ha", "hectáreas": "ha", "km²": "km2",
    "barriles": "bbl", "galones": "gal", "pulg": "in", '"': "in",
}


def normalizar_unidad(unidad: str) -> str:
    """Devuelve la unidad canónica de escritura o lanza ValueError si no se conoce."""
    u = re.sub(r"\s+", " ", unidad.strip())
    if u in UNIDADES:
        return u
    low = u.lower()
    if low in _ALIAS:
        return _ALIAS[low]
    for k in UNIDADES:
        if k.lower() == low:
            return k
    raise ValueError(f"unidad desconocida: {unidad!r}")


def dimension_de(unidad: str) -> Dimension:
    return UNIDADES[normalizar_unidad(unidad)][0]


class Cantidad(BaseModel):
    model_config = ConfigDict(frozen=True)

    valor: float
    unidad: str

    @field_validator("unidad")
    @classmethod
    def _unidad_conocida(cls, v: str) -> str:
        return normalizar_unidad(v)

    @property
    def dimension(self) -> Dimension:
        return UNIDADES[self.unidad][0]

    def canonica(self) -> float:
        _, f, o = UNIDADES[self.unidad]
        return self.valor * f + o

    def a(self, unidad: str) -> float:
        destino = normalizar_unidad(unidad)
        dim, f, o = UNIDADES[destino]
        if dim != self.dimension:
            raise ValueError(f"no se puede convertir {self.unidad} a {destino}")
        return (self.canonica() - o) / f

    def __str__(self) -> str:
        return f"{self.valor:g} {self.unidad}"


def requiere(*dims: Dimension):
    """Validador para Annotated[Cantidad, AfterValidator(requiere(...))]."""

    def _check(c: Cantidad | None) -> Cantidad | None:
        if c is not None and c.dimension not in dims:
            nombres = " o ".join(d.value for d in dims)
            raise ValueError(f"unidad {c.unidad!r} es de {c.dimension.value}; se esperaba {nombres}")
        return c

    return _check
