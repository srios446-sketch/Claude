"""Datos del trámite que no pertenecen al expediente técnico: homoclave, fechas, pago, firmas...

Se guardan en `tramite.json` dentro de la carpeta de salida (o se pasan a `compuerta`).
Todo es opcional: lo que falta se reporta, nunca se inventa.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

NOMBRE_TRAMITE = "tramite.json"


class B(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Firma(B):
    nombre: str | None = None
    firmado: bool = False
    archivo: str | None = None


class Pago(B):
    comprobante: str | None = None     # archivo o referencia del comprobante
    ejercicio: int | None = None       # año de la cuota usada
    nivel: int | None = Field(None, ge=1, le=3)
    monto: float | None = None
    modalidad: Literal["particular", "regional"] | None = None
    fecha_pago: date | None = None
    fuente_cuota: str | None = None    # p. ej. "Anexo 19 RMF 2027" (cuota del año de ingreso)


class Entregables(B):
    impreso_ambos_lados: bool = False
    memorias_usb: int = 0
    version_publica_testada: bool = False
    resumen_cuartillas: int | None = None
    shp_kml_lambert_wgs84: bool = False


class Escenario(B):
    tipo: Literal["peor_caso", "mas_probable", "alterno"]
    porcentaje: float | None = None


class Simulacion(B):
    escenarios: list[Escenario] = Field(default_factory=list)
    umbral_radiacion_kw_m2: list[float] = Field(default_factory=list)
    umbral_sobrepresion_psi: list[float] = Field(default_factory=list)
    toxico_umbrales: list[str] = Field(default_factory=list)   # p. ej. ["IDLH", "TLV8h"]
    viento_ms: float | None = None
    estabilidad: str | None = None
    anios_datos_meteo: float | None = None
    tnt_porcentaje: float | None = None


class Arsh(B):
    fecha: date | None = None
    equipo_multidisciplinario: list[str] = Field(default_factory=list)
    numero_autorizacion: str | None = None


class Tramite(B):
    homoclave: str | None = None
    modalidad: Literal["particular", "regional"] | None = None
    con_aar: bool | None = None            # actividad altamente riesgosa
    # criterios LFD 194-H Tabla A (None = no está en el expediente; no se asume)
    lfd_anp: bool | None = None            # obras o actividades en ANP federal
    lfd_custf: bool | None = None          # requiere autorización de cambio de uso de suelo forestal
    lfd_sustancia_altamente_riesgosa: bool | None = None
    regimen_sasisopa: Literal["industrial_registro", "industrial_autorizacion", "comercial"] | None = None
    # fechas del procedimiento
    fecha_ingreso: date | None = None
    fecha_integracion: date | None = None
    fecha_notificacion_prevencion: date | None = None
    num_prevenciones: int = 0
    plazo_subsanar_otorgado_dias: int | None = None
    fecha_subsanacion: date | None = None
    fecha_solicitud_info_adicional: date | None = None
    num_solicitudes_info_adicional: int = 0
    fecha_entrega_info_adicional: date | None = None
    fecha_observaciones: date | None = None
    fecha_respuesta_observaciones: date | None = None
    num_prorrogas: int = 0
    dias_prorroga: int | None = None
    fecha_notificacion_prorroga: date | None = None
    dias_inhabiles: list[date] = Field(default_factory=list)
    # declaraciones que se contrastan con el catálogo
    plazo_resolucion_declarado_dias: int | None = None
    plazo_resolucion_declarado_tipo: Literal["naturales", "habiles"] | None = None
    efecto_silencio_declarado: Literal["negativa", "positiva"] | None = None
    causal_negativa: str | None = None     # causal citada en una resolución negativa
    formato: str | None = None             # p. ej. FF-ASEA-061
    aviso_pozo: bool = False
    numero_autorizacion_arsh_aviso: str | None = None
    dictamen_tercero: str | None = None    # archivo o referencia del dictamen del Tercero autorizado (SASISOPA)
    # soporte
    pago: Pago = Field(default_factory=Pago)
    firmas: dict[str, Firma] = Field(default_factory=dict)
    entregables: Entregables = Field(default_factory=Entregables)
    simulacion: Simulacion | None = None
    arsh: Arsh = Field(default_factory=Arsh)
    nombres_ajenos: list[str] = Field(default_factory=list)  # nombres de otros clientes a vigilar


def cargar_tramite(carpeta: str | Path) -> Tramite:
    ruta = Path(carpeta) / NOMBRE_TRAMITE
    if not ruta.exists():
        return Tramite()
    return Tramite.model_validate(json.loads(ruta.read_text(encoding="utf-8")))
