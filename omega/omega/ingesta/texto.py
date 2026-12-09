"""Extracción de pares 'Etiqueta: valor' de texto libre (PDF, DOCX, XLSX)."""

from __future__ import annotations

import re
from typing import Callable

from omega.expediente.modelo import Fuente

from .base import (TIPO_INSTALACION, Candidato, Extraccion, mapear, norm, parse_cantidad,
                   parse_fecha)

CONF_TEXTO = 0.8


def _texto(v: str):
    v = re.sub(r"\s+", " ", v).strip().rstrip(";").strip()
    return v or None


def _area(v: str):
    c = parse_cantidad(v)
    return c if c and c["unidad"] in ("m2", "ha", "km2") else None


def _tipo(v: str):
    return mapear(v, TIPO_INSTALACION) or ("otro" if v.strip() else None)


def _etapa(v: str):
    t = norm(v)
    for k, val in (("diseno", "diseno"), ("construccion", "construccion"), ("operacion", "operacion"),
                   ("cierre", "cierre"), ("abandono", "cierre")):
        if k in t:
            return val
    return None


def _rfc(v: str):
    m = re.search(r"[A-ZÑ&]{3,4}\d{6}[A-Z0-9]{3}", v.upper().replace(" ", "").replace("-", ""))
    return m.group(0) if m else None


def _cedula(v: str):
    m = re.search(r"\b\d{7,8}\b", v)
    return m.group(0) if m else None


# etiqueta normalizada -> (ruta, conversor). El orden importa: la etiqueta más larga gana.
ETIQUETAS: dict[str, tuple[str, Callable]] = {
    "nombre del proyecto": ("proyecto.nombre", _texto),
    "proyecto": ("proyecto.nombre", _texto),
    "promovente": ("proyecto.promovente", _texto),
    "razon social": ("proyecto.promovente", _texto),
    "regulado": ("proyecto.promovente", _texto),
    "rfc del responsable tecnico": ("proyecto.responsable_tecnico.rfc", _rfc),
    "rfc del promovente": ("proyecto.rfc", _rfc),
    "rfc": ("proyecto.rfc", _rfc),
    "domicilio": ("proyecto.domicilio", _texto),
    "domicilio fiscal": ("proyecto.domicilio", _texto),
    "correo": ("proyecto.correo", _texto),
    "correo electronico": ("proyecto.correo", _texto),
    "representante legal": ("proyecto.representante_legal.nombre", _texto),
    "poder notarial": ("proyecto.representante_legal.poder_notarial", _texto),
    "responsable tecnico": ("proyecto.responsable_tecnico.nombre", _texto),
    "cedula profesional": ("proyecto.responsable_tecnico.cedula", _cedula),
    "cedula": ("proyecto.responsable_tecnico.cedula", _cedula),
    "profesion": ("proyecto.responsable_tecnico.profesion", _texto),
    "tipo de instalacion": ("proyecto.tipo_instalacion", _tipo),
    "etapa": ("proyecto.etapa", _etapa),
    "direccion": ("ubicacion.direccion", _texto),
    "direccion del sitio": ("ubicacion.direccion", _texto),
    "localidad": ("ubicacion.localidad", _texto),
    "municipio": ("ubicacion.municipio", _texto),
    "estado": ("ubicacion.estado", _texto),
    "entidad federativa": ("ubicacion.estado", _texto),
    "superficie del predio": ("ubicacion.superficie_predio", _area),
    "superficie total del predio": ("ubicacion.superficie_predio", _area),
    "superficie de obra": ("ubicacion.superficie_obra", _area),
    "superficie de construccion": ("ubicacion.superficie_obra", _area),
    "fecha de elaboracion": ("fechas.elaboracion", parse_fecha),
    "inicio de preparacion": ("fechas.inicio_preparacion", parse_fecha),
    "inicio de preparacion del sitio": ("fechas.inicio_preparacion", parse_fecha),
    "inicio de construccion": ("fechas.inicio_construccion", parse_fecha),
    "inicio de operacion": ("fechas.inicio_operacion", parse_fecha),
    "abandono del sitio": ("fechas.abandono_estimado", parse_fecha),
    "abandono estimado": ("fechas.abandono_estimado", parse_fecha),
}

_LINEA = re.compile(r"^\s*([^:\n]{2,60}?)\s*:\s*(.+?)\s*$")
_PERMISO = re.compile(r"permiso\s*(cne|cre|sener|asea)?", re.I)
_ZONA = re.compile(r"zona\s*(?:utm)?\s*:?\s*(\d{1,2})\s*([A-Za-z])?", re.I)
_DATUM = re.compile(r"\b(WGS\s?-?84|ITRF\s?-?2008|NAD\s?-?83|NAD\s?-?27)\b", re.I)


def contexto_geodesico(texto: str) -> dict:
    """Zona UTM, hemisferio y datum mencionados en el texto (para tablas de vértices)."""
    ctx: dict = {}
    m = _ZONA.search(texto)
    if m:
        ctx["zona"] = int(m.group(1))
        letra = (m.group(2) or "").upper()
        # banda de latitud MGRS: C..M sur, N..X norte
        ctx["hemisferio"] = "S" if letra and letra < "N" else "N"
    m = _DATUM.search(texto)
    if m:
        ctx["datum"] = re.sub(r"[\s-]", "", m.group(1)).upper()
    return ctx


def extraer_texto(texto: str, archivo: str, pagina: int | None = None, extractor: str = "texto",
                  ubicacion_prefijo: str = "") -> Extraccion:
    out = Extraccion(contexto=contexto_geodesico(texto))
    for i, linea in enumerate(texto.splitlines(), 1):
        m = _LINEA.match(linea)
        if not m:
            continue
        etiqueta, valor = norm(m.group(1)), m.group(2)
        fuente = Fuente(archivo=archivo, pagina=pagina, ubicacion=f"{ubicacion_prefijo}línea {i}",
                        extractor=extractor, confianza=CONF_TEXTO, texto_original=linea.strip()[:300])
        pm = _PERMISO.fullmatch(etiqueta) or (etiqueta.startswith("numero de permiso") and _PERMISO.search(etiqueta))
        if pm:
            numero = _texto(valor)
            if numero:
                out.candidatos.append(Candidato(f"permisos[{numero}].numero", numero, fuente))
                if pm.group(1):
                    out.candidatos.append(Candidato(f"permisos[{numero}].autoridad", pm.group(1).upper(), fuente))
            continue
        if etiqueta not in ETIQUETAS:
            continue
        ruta, conv = ETIQUETAS[etiqueta]
        v = conv(valor)
        if v is None:
            out.avisos.append(f"{archivo}{f' p.{pagina}' if pagina else ''}: no se pudo leer {etiqueta!r} = {valor!r}")
            continue
        out.candidatos.append(Candidato(ruta, v, fuente))
    return out
