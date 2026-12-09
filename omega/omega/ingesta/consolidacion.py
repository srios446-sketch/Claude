"""Consolidación: única puerta de entrada de datos extraídos al expediente.

Reglas:
→ Mismo dato con el mismo valor en varias fuentes: se aplica y se guardan todas las fuentes.
→ Mismo dato con valores distintos (entre archivos, o contra lo que ya tiene el expediente):
  CONFLICTO. No se aplica; lo resuelve una persona (`resolver_conflicto`), lo que cuenta como HITL 1.
→ Un dato confirmado por una persona nunca se sobrescribe automáticamente.
→ Si aplicar un valor rompe una validación del esquema, se rechaza y se informa.
Igualdad: cantidades en unidades canónicas (tolerancia relativa 0.1 %), polígonos vértice
a vértice (0.5 m en UTM, ~0.5 m en geográficas), textos idénticos salvo espacios.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from pydantic import ValidationError

from omega.expediente.modelo import (Conflicto, Expediente, Fuente, OpcionConflicto, Procedencia,
                                     normalizar_texto)
from omega.expediente.unidades import Cantidad

from .base import Candidato, es_cas

TOL_REL = 1e-3
TOL_UTM_M = 0.5
TOL_GEO_GRADOS = 5e-6
CLAVES = {"sustancias": "cas|nombre", "equipos": "tag", "nodos": "id", "receptores": "nombre", "permisos": "numero"}
ORDEN = ["proyecto", "ubicacion", "fechas", "sustancias", "equipos", "nodos", "receptores", "permisos"]
_SEG = re.compile(r"^(\w+)(?:\[(.+)\])?$")


@dataclass
class ResultadoConsolidacion:
    expediente: Expediente
    aplicados: list[str] = field(default_factory=list)
    confirmados_por_coincidencia: list[str] = field(default_factory=list)
    conflictos_nuevos: list[Conflicto] = field(default_factory=list)
    rechazados: list[tuple[str, str]] = field(default_factory=list)


# ---------------------------------------------------------------- rutas
def _partir(ruta: str) -> list[tuple[str, str | None]]:
    # la clave entre corchetes puede contener puntos (p. ej. "PL/123.4"): se separa con cuidado
    partes, actual, prof = [], "", 0
    for ch in ruta:
        if ch == "[":
            prof += 1
        elif ch == "]":
            prof -= 1
        if ch == "." and prof == 0:
            partes.append(actual)
            actual = ""
        else:
            actual += ch
    partes.append(actual)
    out = []
    for p in partes:
        m = _SEG.match(p) if "[" not in p else re.match(r"^(\w+)\[(.+)\]$", p)
        if not m:
            raise ValueError(f"ruta inválida: {ruta}")
        out.append((m.group(1), m.group(2)))
    return out


def _coincide(item: dict, lista: str, clave: str) -> bool:
    k = normalizar_texto(clave)
    if lista == "sustancias":
        return k in (normalizar_texto(item.get("cas") or ""), normalizar_texto(item.get("nombre") or ""))
    return normalizar_texto(str(item.get(CLAVES[lista]) or "")) == k


def _nuevo_item(lista: str, clave: str) -> dict:
    if lista == "sustancias":
        return {"cas": clave} if es_cas(clave) else {"nombre": clave}
    return {CLAVES[lista]: clave}


def obtener(d: dict, ruta: str) -> Any:
    obj: Any = d
    for nombre, clave in _partir(ruta):
        if not isinstance(obj, dict):
            return None
        obj = obj.get(nombre)
        if clave is not None:
            obj = next((it for it in (obj or []) if _coincide(it, nombre, clave)), None)
        if obj is None:
            return None
    return obj


def asignar(d: dict, ruta: str, valor: Any) -> None:
    segs = _partir(ruta)
    obj = d
    for i, (nombre, clave) in enumerate(segs):
        ultimo = i == len(segs) - 1
        if clave is None:
            if ultimo:
                obj[nombre] = valor
                return
            if obj.get(nombre) is None:
                obj[nombre] = {}
            obj = obj[nombre]
        else:
            lista = obj.setdefault(nombre, [])
            item = next((it for it in lista if _coincide(it, nombre, clave)), None)
            if item is None:
                item = _nuevo_item(nombre, clave)
                lista.append(item)
            if ultimo:
                raise ValueError(f"ruta sin campo final: {ruta}")
            obj = item


# ---------------------------------------------------------------- igualdad
def _es_cantidad(v: Any) -> bool:
    return isinstance(v, dict) and set(v) >= {"valor", "unidad"}


def _cerca(a: float, b: float) -> bool:
    return abs(a - b) <= TOL_REL * max(abs(a), abs(b), 1e-12)


def _poligono_igual(a: dict, b: dict) -> bool:
    if ("zona" in a) != ("zona" in b):
        return False
    if "zona" in a:
        if (a["zona"], a.get("hemisferio", "N"), a["datum"]) != (b["zona"], b.get("hemisferio", "N"), b["datum"]):
            return False
        xy = lambda p: [(v["este"], v["norte"]) for v in p["vertices"]]  # noqa: E731
        tol = TOL_UTM_M
    else:
        if a.get("datum", "WGS84") != b.get("datum", "WGS84"):
            return False
        xy = lambda p: [(v["lon"], v["lat"]) for v in p["vertices"]]  # noqa: E731
        tol = TOL_GEO_GRADOS
    va, vb = xy(a)[:-1], xy(b)[:-1]  # sin el vértice de cierre
    if len(va) != len(vb):
        return False
    # mismo conjunto de vértices, sin importar el vértice inicial ni el sentido de recorrido
    return all(any(abs(x - x2) <= tol and abs(y - y2) <= tol for x2, y2 in vb) for x, y in va)


def iguales(a: Any, b: Any) -> bool:
    if _es_cantidad(a) and _es_cantidad(b):
        try:
            ca, cb = Cantidad(**a), Cantidad(**b)
        except ValueError:
            return a == b
        return ca.dimension == cb.dimension and _cerca(ca.canonica(), cb.canonica())
    if isinstance(a, dict) and isinstance(b, dict) and "vertices" in a and "vertices" in b:
        return _poligono_igual(a, b)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return _cerca(float(a), float(b))
    if isinstance(a, str) and isinstance(b, str):
        return " ".join(a.split()) == " ".join(b.split())
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(iguales(x, y) for x, y in zip(a, b))
    return a == b


def _motivo(valores: list[Any]) -> str:
    if all(isinstance(v, str) for v in valores) and len({normalizar_texto(v) for v in valores}) == 1:
        return "difieren solo en mayúsculas o acentos (el nombre debe ser idéntico en todo el expediente)"
    return "valores distintos en dos o más fuentes"


# ---------------------------------------------------------------- consolidación
def _alias_sustancias(candidatos: list[Candidato], exp: Expediente) -> list[Candidato]:
    """Unifica la clave de una sustancia: si en algún lado aparece nombre + CAS, se usa el CAS."""
    alias: dict[str, str] = {}
    for s in exp.sustancias:
        if s.cas and s.nombre:
            alias[normalizar_texto(s.nombre)] = s.cas
    for c in candidatos:
        m = re.match(r"^sustancias\[(.+)\]\.nombre$", c.campo)
        if m and es_cas(m.group(1)) and isinstance(c.valor, str):
            alias.setdefault(normalizar_texto(c.valor), m.group(1))
    out = []
    for c in candidatos:
        m = re.match(r"^(sustancias)\[(.+?)\]\.(.+)$", c.campo)
        if m and not es_cas(m.group(2)) and normalizar_texto(m.group(2)) in alias:
            c = Candidato(f"sustancias[{alias[normalizar_texto(m.group(2))]}].{m.group(3)}", c.valor, c.fuente)
        out.append(c)
    return out


def _agrupar(valores: list[tuple[Any, Fuente]]) -> list[tuple[Any, list[Fuente]]]:
    grupos: list[tuple[Any, list[Fuente]]] = []
    for v, f in valores:
        for g in grupos:
            if iguales(g[0], v):
                g[1].append(f)
                break
        else:
            grupos.append((v, [f]))
    # el representante de cada grupo es el de mayor confianza
    return [(max(((v2, f2) for v2, f2 in valores if iguales(v2, g[0])), key=lambda t: t[1].confianza)[0], g[1])
            for g in grupos]


def _sin_duplicar(fuentes: list[Fuente]) -> list[Fuente]:
    vistos, out = set(), []
    for f in fuentes:
        k = (f.archivo, f.pagina, f.ubicacion, f.extractor)
        if k not in vistos:
            vistos.add(k)
            out.append(f)
    return out


def _orden(campo: str) -> tuple:
    raiz = _partir(campo)[0][0]
    sub = 0 if campo.endswith((".cas", ".nombre", ".tag", ".id", ".numero")) else 1
    return (ORDEN.index(raiz) if raiz in ORDEN else 99, sub, campo)


def consolidar(exp: Expediente, candidatos: list[Candidato]) -> ResultadoConsolidacion:
    candidatos = _alias_sustancias(candidatos, exp)
    datos = exp.model_dump(mode="json")
    res = ResultadoConsolidacion(expediente=exp)
    por_campo: dict[str, list[tuple[Any, Fuente]]] = {}
    for c in candidatos:
        por_campo.setdefault(c.campo, []).append((c.valor, c.fuente))

    for campo in sorted(por_campo, key=_orden):
        grupos = _agrupar(por_campo[campo])
        actual = obtener(datos, campo)
        proc = Procedencia.model_validate(datos["procedencia"][campo]) if campo in datos["procedencia"] else None
        pendiente = next((c for c in datos["conflictos"] if c["campo"] == campo and not c["resuelto"]), None)

        if actual is not None:
            fuentes_actual = proc.fuentes if proc else [Fuente(archivo="expediente.json", extractor="previo")]
            if all(iguales(actual, v) for v, _ in grupos):
                p = proc or Procedencia()
                p.fuentes = _sin_duplicar(p.fuentes + [f for _, fs in grupos for f in fs])
                datos["procedencia"][campo] = p.model_dump(mode="json")
                res.confirmados_por_coincidencia.append(campo)
                continue
            grupos = _agrupar([(actual, f) for f in fuentes_actual] + [(v, f) for v, fs in grupos for f in fs])

        if pendiente is not None:  # ya hay un conflicto abierto: se suman las nuevas fuentes/opciones
            ops = [(o["valor"], [Fuente.model_validate(f) for f in o["fuentes"]]) for o in pendiente["opciones"]]
            todos = [(v, f) for v, fs in ops for f in fs] + [(v, f) for v, fs in grupos for f in fs]
            grupos = _agrupar(todos)
            pendiente["opciones"] = [OpcionConflicto(valor=v, fuentes=_sin_duplicar(fs)).model_dump(mode="json")
                                     for v, fs in grupos]
            continue

        if len(grupos) > 1:
            conf = Conflicto(id=f"C{len(datos['conflictos']) + 1:03d}", campo=campo,
                             motivo=_motivo([v for v, _ in grupos]),
                             opciones=[OpcionConflicto(valor=v, fuentes=_sin_duplicar(fs)) for v, fs in grupos])
            datos["conflictos"].append(conf.model_dump(mode="json"))
            res.conflictos_nuevos.append(conf)
            continue

        valor, fuentes = grupos[0]
        prueba = _copia(datos)
        try:
            asignar(prueba, campo, valor)
            Expediente.model_validate(prueba)
        except (ValidationError, ValueError) as e:
            res.rechazados.append((campo, _mensaje(e)))
            continue
        datos = prueba
        datos["procedencia"][campo] = Procedencia(fuentes=_sin_duplicar(fuentes)).model_dump(mode="json")
        res.aplicados.append(campo)

    res.expediente = Expediente.model_validate(datos)
    return res


def _copia(d: dict) -> dict:
    import copy
    return copy.deepcopy(d)


def _mensaje(e: Exception) -> str:
    if isinstance(e, ValidationError):
        return "; ".join(err["msg"].removeprefix("Value error, ") for err in e.errors())
    return str(e)


def resolver_conflicto(exp: Expediente, conflicto_id: str, persona: str, opcion: int | None = None,
                       valor: Any = None) -> Expediente:
    """HITL 1: una persona elige una opción (índice desde 0) o captura el valor correcto."""
    if not persona or not persona.strip():
        raise ValueError("indica la persona que resuelve (HITL 1)")
    datos = exp.model_dump(mode="json")
    c = next((c for c in datos["conflictos"] if c["id"] == conflicto_id), None)
    if c is None:
        raise KeyError(f"no existe el conflicto {conflicto_id}")
    if c["resuelto"]:
        raise ValueError(f"el conflicto {conflicto_id} ya está resuelto")
    if opcion is not None:
        if not 0 <= opcion < len(c["opciones"]):
            raise ValueError(f"opción {opcion} fuera de rango (0 a {len(c['opciones']) - 1})")
        elegido = c["opciones"][opcion]["valor"]
        fuentes = c["opciones"][opcion]["fuentes"]
    elif valor is not None:
        elegido = valor
        fuentes = [Fuente(archivo="captura manual", extractor="hitl1").model_dump(mode="json")]
    else:
        raise ValueError("indica opcion o valor")
    asignar(datos, c["campo"], elegido)
    c.update(resuelto=True, resuelto_por=persona, valor_elegido=elegido)
    datos["procedencia"][c["campo"]] = Procedencia(
        fuentes=[Fuente.model_validate(f) for f in fuentes], confirmado_hitl1=True, confirmado_por=persona,
        fecha_confirmacion=datetime.now()).model_dump(mode="json")
    return Expediente.model_validate(datos)
