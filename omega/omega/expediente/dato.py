"""Captura genérica de un dato del expediente por ruta (`ubicacion.direccion`, `sustancias.0.hds`).

Reutiliza de la ingesta la igualdad, el mensaje de error y la clave de lista para la procedencia.
Reglas: valida con el modelo (si falla no se escribe nada); un dato confirmado (HITL 1) no se pisa
con un valor distinto sin `confirmo`; la procedencia lleva fuente, persona y fecha.
"""
from __future__ import annotations

import json
from datetime import datetime
from typing import Any

from pydantic import ValidationError

from omega.ingesta.consolidacion import CLAVES, _mensaje, iguales

from .modelo import Expediente, Fuente, Procedencia

_VEDADAS = {"procedencia", "conflictos", "version_esquema"}


class ErrorDato(ValueError):
    pass


def _pasos(ruta: str) -> list[str]:
    pasos = ruta.strip().split(".")
    if not ruta.strip() or "" in pasos:
        raise ErrorDato(f"ruta inválida: {ruta!r}")
    if pasos[0] in _VEDADAS:
        raise ErrorDato(f"{pasos[0]} no se captura a mano")
    return pasos


def _recorrer(datos: dict, pasos: list[str]) -> tuple[Any, Any, str, str]:
    """Devuelve (contenedor, llave, ruta canónica) del último paso; la canónica usa lista[clave] como la ingesta."""
    obj, canon = datos, []
    for i, p in enumerate(pasos):
        ultimo = i == len(pasos) - 1
        if isinstance(obj, list):
            if not p.isdigit() or int(p) >= len(obj):
                raise ErrorDato(f"índice {p!r} fuera de la lista (hay {len(obj)} elementos)")
            llave: Any = int(p)
            lista, it = pasos[i - 1], obj[llave]
            clave = (it.get("cas") or it.get("nombre")) if lista == "sustancias" else \
                it.get(CLAVES[lista]) if lista in CLAVES else None
            if clave:
                canon[-1] = f"{lista}[{clave}]"
        elif isinstance(obj, dict):
            if p not in obj:
                raise ErrorDato(f"no existe el campo {p!r} (campos: {', '.join(obj)})")
            llave = p
            canon.append(p)
        else:
            raise ErrorDato(f"{'.'.join(pasos[:i])} es un valor simple, no tiene {p!r}")
        if ultimo:
            return obj, llave, ".".join(canon)
        obj = obj[llave]
    raise ErrorDato("ruta vacía")


def ver(exp: Expediente, ruta: str) -> tuple[Any, Procedencia | None]:
    datos = exp.model_dump(mode="json")
    cont, llave, canon = _recorrer(datos, _pasos(ruta))
    return cont[llave], exp.procedencia.get(canon)


def poner(exp: Expediente, ruta: str, valor: str, persona: str, fuente: str | None = None,
          confirmo: bool = False) -> tuple[Expediente, str]:
    """Devuelve (expediente nuevo, ruta canónica). No modifica `exp` ni escribe a disco."""
    if not persona or not persona.strip():
        raise ErrorDato("indica la persona que captura (--persona)")
    datos = exp.model_dump(mode="json")
    cont, llave, canon = _recorrer(datos, _pasos(ruta))
    previa = exp.procedencia.get(canon)
    actual = cont[llave]
    # el texto se prueba tal cual y luego como JSON (números, fechas entre comillas, objetos, null)
    candidatos = [valor]
    try:
        candidatos.append(json.loads(valor))
    except ValueError:
        pass
    ultimo_error = ""
    for cand in candidatos:
        prueba = exp.model_dump(mode="json")
        c2, l2, _ = _recorrer(prueba, _pasos(ruta))
        c2[l2] = cand
        try:
            nuevo = Expediente.model_validate(prueba)
        except (ValidationError, ValueError) as e:
            ultimo_error = _mensaje(e)
            continue
        break
    else:
        raise ErrorDato(f"{ruta}: {ultimo_error}")
    if previa and previa.confirmado_hitl1 and not confirmo and not iguales(actual, cont_valor(nuevo, ruta)):
        raise ErrorDato(f"{ruta} ya está confirmado por {previa.confirmado_por or 'una persona'} (HITL 1); "
                        "usa --confirmo para sobrescribirlo")
    ahora = datetime.now()
    nuevo.procedencia[canon] = Procedencia(
        fuentes=[Fuente(archivo=fuente or "captura manual", extractor="dato poner",
                        ubicacion=f"{persona.strip()}, {ahora:%Y-%m-%d %H:%M}")],
        confirmado_hitl1=confirmo, confirmado_por=persona.strip() if confirmo else None,
        fecha_confirmacion=ahora if confirmo else None)
    return nuevo, canon


def cont_valor(exp: Expediente, ruta: str) -> Any:
    return ver(exp, ruta)[0]
