"""Borrador de HAZOP con la API de Claude. Es una propuesta (origen BORRADOR IA): nada queda confirmado.
La sesión del equipo multidisciplinario lo revisa, corrige y firma con `omega arsh hazop-importar --persona P --confirmo` (HITL 2)."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

from omega.expediente.modelo import Expediente, FilaHazop

from . import hazop as H

MODELO = "claude-opus-5-5"
ORIGEN = "BORRADOR IA"
_TXT = {"type": "string"}


class ErrorBorrador(ValueError):
    pass


def _tool(esc: dict) -> dict:
    fila = {"type": "object", "additionalProperties": False,
            "required": ["nodo", "parametro", "palabra_guia", "desviacion", "causa", "consecuencia", "salvaguardas",
                         "frecuencia", "severidad", "recomendacion", "receptor"],
            "properties": {"nodo": _TXT, "parametro": _TXT, "palabra_guia": _TXT, "desviacion": _TXT, "causa": _TXT,
                           "consecuencia": _TXT, "salvaguardas": _TXT, "recomendacion": _TXT,
                           "receptor": {"type": "string", "enum": list(esc["severidad"])},
                           "frecuencia": {"type": "integer", "enum": [int(i) for i in esc["frecuencia"]]},
                           "severidad": {"type": "integer", "enum": sorted({int(i) for d in esc["severidad"].values() for i in d["niveles"]})}}}
    return {"name": "registrar_hazop", "description": "Registra las filas del borrador HAZOP.",
            "input_schema": {"type": "object", "required": ["filas"], "properties": {"filas": {"type": "array", "items": fila}}}}


def _contexto(exp: Expediente) -> str:
    textos = [f.texto_original[:500] for p in exp.procedencia.values() for f in p.fuentes if f.texto_original][:20]
    d = {"proceso": exp.proyecto.descripcion, "tipo_instalacion": getattr(exp.proyecto.tipo_instalacion, "value", None),
         "sustancias": [s.model_dump(mode="json", exclude_none=True) for s in exp.sustancias],
         "equipos": [e.model_dump(mode="json", exclude_none=True) for e in exp.equipos],
         "nodos": [n.model_dump(mode="json", exclude_none=True) for n in exp.nodos],
         "textos_extraidos_de_insumos_PID": textos}
    return json.dumps(d, ensure_ascii=False, indent=1)


def borrador_hazop(exp: Expediente, cliente=None, esc: dict | None = None) -> list[FilaHazop]:
    """Pide a Claude las filas HAZOP y las pasa por el validador estricto del importador. `cliente`: anthropic.Anthropic (o mock)."""
    if not (exp.proyecto.descripcion or "").strip():
        raise ErrorBorrador("el expediente no trae proyecto.descripcion (descripción del proceso); sin ella no se genera el borrador")
    if not exp.nodos:
        raise ErrorBorrador("el expediente no trae nodos de proceso; el HAZOP se arma por nodo")
    if cliente is None:
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise ErrorBorrador("falta la variable de entorno ANTHROPIC_API_KEY")
        import anthropic
        cliente = anthropic.Anthropic()
    esc = esc or H.escalas()
    prompt = ("Eres facilitador HAZOP. Con los datos del expediente (JSON) propone filas HAZOP por nodo: parámetro, palabra guía, "
              "desviación, causa, consecuencia, salvaguardas (solo las que consten en los datos; si no constan, dilo), frecuencia "
              f"y severidad con estas escalas: frecuencia {json.dumps(esc['frecuencia'], ensure_ascii=False)}; severidad "
              f"por receptor (una fila por receptor afectado) {json.dumps(esc['severidad'], ensure_ascii=False)}. Usa solo ids de nodo existentes. Riesgo alto o crítico exige "
              "recomendación. No inventes datos del proyecto.\n\n" + _contexto(exp))
    r = cliente.messages.create(model=MODELO, max_tokens=8000, tools=[_tool(esc)],
                                tool_choice={"type": "tool", "name": "registrar_hazop"},
                                messages=[{"role": "user", "content": prompt}])
    bloques = [b for b in r.content if getattr(b, "type", None) == "tool_use"]
    if not bloques or not isinstance(bloques[0].input.get("filas"), list):
        raise ErrorBorrador("la respuesta de Claude no trae la herramienta registrar_hazop con filas")
    filas = [FilaHazop(**{**{k: v for k, v in f.items() if k in FilaHazop.model_fields}, "origen": ORIGEN})
             if _ok(f) else f for f in bloques[0].input["filas"]]
    if any(isinstance(f, dict) for f in filas):
        raise ErrorBorrador("respuesta de Claude inválida: filas con campos faltantes o de tipo incorrecto")
    with tempfile.TemporaryDirectory() as d:  # mismo validador estricto que la importación
        try:
            return H.validar(H.plantilla(exp, Path(d) / "b.xlsx", esc, filas), exp, esc)
        except H.ErrorHazop as e:
            raise ErrorBorrador(f"el borrador de Claude no pasa la validación: {e}") from e


def _ok(f) -> bool:
    try:
        FilaHazop(**{k: v for k, v in f.items() if k in FilaHazop.model_fields}, origen=ORIGEN)
        return True
    except Exception:
        return False
