"""Tipos comunes de la ingesta y utilidades de lectura de valores.

Un extractor NUNCA escribe en el expediente: devuelve candidatos con su
procedencia. Solo `consolidacion.consolidar` los aplica, y detecta conflictos.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from typing import Any

from omega.expediente.modelo import Fuente, normalizar_texto
from omega.expediente.unidades import normalizar_unidad


@dataclass
class Candidato:
    campo: str          # ruta en el expediente, p. ej. "proyecto.rfc" o "equipos[TQ-01].capacidad"
    valor: Any          # JSON: str, número, {"valor","unidad"}, polígono como dict
    fuente: Fuente


@dataclass
class Extraccion:
    candidatos: list[Candidato] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    contexto: dict[str, Any] = field(default_factory=dict)  # zona/datum detectados en el texto

    def extend(self, otra: "Extraccion") -> None:
        self.candidatos += otra.candidatos
        self.avisos += otra.avisos
        for k, v in otra.contexto.items():
            self.contexto.setdefault(k, v)


# ---------------------------------------------------------------- números
def parse_numero(s: Any) -> float | None:
    """Lee '1,250.50', '1 250,5', '60000', 12.5 -> float. None si no hay número."""
    if s is None:
        return None
    if isinstance(s, (int, float)):
        return float(s)
    t = str(s).strip().replace(" ", " ")
    m = re.search(r"-?\d[\d\s.,]*", t)
    if not m:
        return None
    n = m.group(0).strip().replace(" ", "")
    if "," in n and "." in n:
        n = n.replace(",", "") if n.rfind(".") > n.rfind(",") else n.replace(".", "").replace(",", ".")
    elif "," in n:
        partes = n.split(",")
        # una coma seguida de exactamente 3 dígitos se toma como separador de miles
        n = n.replace(",", "") if all(len(p) == 3 for p in partes[1:]) else n.replace(",", ".")
    n = n.rstrip(".")
    try:
        return float(n)
    except ValueError:
        return None


_UNIDAD_RE = re.compile(
    r"(kgf?/cm[2²]|kg/cm[2²]|m[2²³3]|km[2²]|psig?|psia|kpa|mpa|bar|°\s?[cf]|º\s?[cf]|\bk\b|\bha\b|"
    r"hect[aá]reas|litros|lts?\b|\bl\b|\bkg\b|\bt\b|toneladas|bbl|barriles|gal|\bm\b)", re.I)


def parse_unidad(s: str | None) -> str | None:
    if not s:
        return None
    m = _UNIDAD_RE.search(str(s))
    if not m:
        return None
    try:
        return normalizar_unidad(m.group(0).replace(" ", ""))
    except ValueError:
        return None


def parse_cantidad(valor: Any, unidad_columna: str | None = None) -> dict | None:
    n = parse_numero(valor)
    if n is None:
        return None
    texto = str(valor)
    resto = re.sub(r"-?\d[\d\s.,]*", " ", texto, count=1) if not isinstance(valor, (int, float)) else ""
    u = parse_unidad(resto) or unidad_columna
    if u is None:
        return None
    return {"valor": n, "unidad": u}


def unidad_de_encabezado(h: str) -> str | None:
    m = re.search(r"\(([^)]*)\)|\[([^\]]*)\]", h or "")
    if m:
        return parse_unidad(m.group(1) or m.group(2))
    return None


def parse_fecha(s: Any) -> str | None:
    if s is None:
        return None
    if isinstance(s, date):
        return date(s.year, s.month, s.day).isoformat()
    t = str(s).strip()
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    else:
        m = re.search(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", t)
        if not m:
            return None
        d, mo, y = map(int, m.groups())
    try:
        return date(y, mo, d).isoformat()
    except ValueError:
        return None


_CAS_RE = re.compile(r"\b\d{2,7}-\d{2}-\d\b")


def es_cas(s: str) -> bool:
    return bool(_CAS_RE.fullmatch(s.strip()))


def norm(s: Any) -> str:
    return normalizar_texto(str(s or ""))


ESTADO_FISICO = {"liquido": "liquido", "gas licuado": "gas_licuado", "glp": "gas_licuado",
                 "gas": "gas", "solido": "solido", "gaseoso": "gas", "licuado": "gas_licuado"}

TIPO_INSTALACION = {
    "estacion de servicio": "estacion_servicio", "gasolinera": "estacion_servicio",
    "gas lp": "gas_lp", "gas l.p.": "gas_lp", "planta de gas": "gas_lp",
    "gas natural": "gas_natural", "ducto": "ducto", "gasoducto": "ducto", "poliducto": "ducto",
    "almacenamiento": "almacenamiento", "terminal de almacenamiento": "almacenamiento",
}


def mapear(texto: str, tabla: dict[str, str]) -> str | None:
    t = norm(texto)
    for k in sorted(tabla, key=len, reverse=True):
        if k in t:
            return tabla[k]
    return None
