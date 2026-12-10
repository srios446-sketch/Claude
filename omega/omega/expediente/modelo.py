"""Esquema del expediente maestro único de O.M.E.G.A.

Regla: todos los datos del proyecto viven aquí. Ningún documento (ARSH/ERA,
MIA, SASISOPA) toma datos de otro lado. Cada dato lleva su procedencia
(archivo, página, confianza) y si una persona lo confirmó (HITL 1).

Tres niveles de revisión:
→ validación dura (pydantic): errores intrínsecos que impiden guardar
  (obra > predio, polígono abierto o inválido, unidades de otra dimensión,
  referencias rotas, TAG duplicado, CAS mal formado).
→ coherencia(): advertencias cruzadas que debe revisar una persona
  (área del polígono ≠ superficie declarada, UTM ≠ geográficas, zona UTM).
→ faltantes(instrumento): campos obligatorios por instrumento.
"""

from __future__ import annotations

import re
import unicodedata
from datetime import date, datetime
from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import (AfterValidator, BaseModel, ConfigDict, Field, field_validator,
                      model_validator)
from shapely.geometry import Polygon

from .unidades import Cantidad, Dimension, requiere

VERSION_ESQUEMA = "1.0"

Presion = Annotated[Cantidad | None, AfterValidator(requiere(Dimension.presion))]
Temperatura = Annotated[Cantidad | None, AfterValidator(requiere(Dimension.temperatura))]
Area = Annotated[Cantidad | None, AfterValidator(requiere(Dimension.area))]
Inventario = Annotated[Cantidad | None, AfterValidator(requiere(Dimension.masa, Dimension.volumen))]


class Base(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra="forbid")


def normalizar_texto(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().casefold()


# ---------------------------------------------------------------- catálogos
class TipoInstalacion(StrEnum):
    estacion_servicio = "estacion_servicio"
    gas_lp = "gas_lp"
    gas_natural = "gas_natural"
    ducto = "ducto"
    almacenamiento = "almacenamiento"
    otro = "otro"


class Actividad(StrEnum):
    """Actividad regulada; define el régimen SASISOPA (DACG com. art. 3; ind. art. 2)."""
    expendio_publico = "expendio_publico"
    distribucion = "distribucion"
    almacenamiento = "almacenamiento"
    transporte_ducto = "transporte_ducto"
    procesamiento = "procesamiento"
    otro = "otro"


class Instrumento(StrEnum):
    ARSH = "ARSH"
    MIA = "MIA"
    SASISOPA = "SASISOPA"


class EstadoFisico(StrEnum):
    solido = "solido"
    liquido = "liquido"
    gas = "gas"
    gas_licuado = "gas_licuado"


class Autoridad(StrEnum):
    CNE = "CNE"
    CRE = "CRE"
    SENER = "SENER"
    ASEA = "ASEA"
    municipal = "municipal"
    otra = "otra"


class Datum(StrEnum):
    WGS84 = "WGS84"
    ITRF2008 = "ITRF2008"
    NAD83 = "NAD83"
    NAD27 = "NAD27"


class TipoReceptor(StrEnum):
    vivienda = "vivienda"
    escuela = "escuela"
    hospital = "hospital"
    guarderia = "guarderia"
    centro_reunion = "centro_reunion"
    industria = "industria"
    cuerpo_agua = "cuerpo_agua"
    anp = "anp"
    otro = "otro"


# ---------------------------------------------------------------- procedencia
class Fuente(Base):
    archivo: str
    pagina: int | None = None
    ubicacion: str | None = None  # p. ej. "tabla 2, fila 3" u "Hoja1!B4"
    extractor: str = "manual"
    confianza: float = Field(1.0, ge=0, le=1)
    texto_original: str | None = None


class Procedencia(Base):
    fuentes: list[Fuente] = Field(default_factory=list)
    confirmado_hitl1: bool = False
    confirmado_por: str | None = None
    fecha_confirmacion: datetime | None = None


class OpcionConflicto(Base):
    valor: Any
    fuentes: list[Fuente]


class Conflicto(Base):
    id: str
    campo: str
    opciones: list[OpcionConflicto]
    motivo: str = "valores distintos en dos o más fuentes"
    resuelto: bool = False
    resuelto_por: str | None = None
    valor_elegido: Any = None


# ---------------------------------------------------------------- personas
_RFC = re.compile(r"^[A-ZÑ&]{3,4}\d{6}[A-Z0-9]{3}$")


def validar_rfc(v: str | None) -> str | None:
    if v is None:
        return v
    v = v.strip().upper().replace(" ", "").replace("-", "")
    if not _RFC.match(v):
        raise ValueError(f"RFC con formato inválido: {v}")
    return v


class Persona(Base):
    nombre: str | None = None
    rfc: str | None = None
    cargo: str | None = None

    @field_validator("rfc")
    @classmethod
    def _rfc(cls, v):
        return validar_rfc(v)


class RepresentanteLegal(Persona):
    poder_notarial: str | None = None


class ResponsableTecnico(Persona):
    cedula: str | None = None
    profesion: str | None = None

    @field_validator("cedula")
    @classmethod
    def _cedula(cls, v):
        if v is None:
            return v
        v = v.strip()
        if not re.fullmatch(r"\d{7,8}", v):
            raise ValueError(f"cédula profesional debe tener 7 u 8 dígitos: {v}")
        return v


class Proyecto(Base):
    nombre: str | None = None
    promovente: str | None = None  # razón social
    rfc: str | None = None
    domicilio: str | None = None
    correo: str | None = None
    representante_legal: RepresentanteLegal = Field(default_factory=RepresentanteLegal)
    responsable_tecnico: ResponsableTecnico = Field(default_factory=ResponsableTecnico)
    tipo_instalacion: TipoInstalacion | None = None
    actividad: Actividad | None = None
    etapa: Literal["diseno", "construccion", "operacion", "cierre"] | None = None
    descripcion: str | None = None
    curr: str | None = None                        # Clave Única de Registro del Regulado (PPA 5.1.III)
    autorizacion_sasisopa: str | None = None       # PPA 5.1.IV
    oficio_impacto_riesgo: str | None = None       # PPA 5.2.VI
    oficio_observaciones_era: str | None = None    # PPA 5.2.VII
    trabajadores_por_turno: int | None = Field(None, ge=0)  # PPA 5.2.V

    @field_validator("rfc")
    @classmethod
    def _rfc(cls, v):
        return validar_rfc(v)


# ---------------------------------------------------------------- ubicación
class VerticeUTM(Base):
    id: str | None = None
    este: float = Field(ge=100_000, le=900_000)
    norte: float = Field(ge=0, le=10_000_000)


class VerticeGeo(Base):
    id: str | None = None
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)


def _validar_anillo(xy: list[tuple[float, float]], tol: float) -> None:
    if len(xy) < 4:
        raise ValueError("el polígono necesita al menos 3 vértices distintos y el de cierre")
    (x0, y0), (xn, yn) = xy[0], xy[-1]
    if abs(x0 - xn) > tol or abs(y0 - yn) > tol:
        raise ValueError("el polígono no está cerrado: el último vértice debe repetir el primero")
    pol = Polygon(xy)
    if not pol.is_valid:
        from shapely.validation import explain_validity
        raise ValueError(f"polígono inválido: {explain_validity(pol)}")
    if pol.area <= 0:
        raise ValueError("polígono de área cero")


class PoligonoUTM(Base):
    zona: int = Field(ge=1, le=60)
    hemisferio: Literal["N", "S"] = "N"
    datum: Datum
    vertices: list[VerticeUTM]

    @model_validator(mode="after")
    def _cerrado_valido(self):
        _validar_anillo([(v.este, v.norte) for v in self.vertices], tol=0.01)
        return self

    @property
    def area_m2(self) -> float:
        return Polygon([(v.este, v.norte) for v in self.vertices]).area


class PoligonoGeo(Base):
    datum: Datum = Datum.WGS84
    vertices: list[VerticeGeo]

    @model_validator(mode="after")
    def _cerrado_valido(self):
        _validar_anillo([(v.lon, v.lat) for v in self.vertices], tol=1e-7)
        return self


class Ubicacion(Base):
    direccion: str | None = None
    localidad: str | None = None
    municipio: str | None = None
    estado: str | None = None
    poligono_utm: PoligonoUTM | None = None
    poligono_geo: PoligonoGeo | None = None
    superficie_predio: Area = None
    superficie_obra: Area = None

    @model_validator(mode="after")
    def _obra_menor_que_predio(self):
        p, o = self.superficie_predio, self.superficie_obra
        if p is not None and o is not None and o.canonica() > p.canonica() + 1e-6:
            raise ValueError(f"superficie de obra ({o}) mayor que la del predio ({p})")
        return self


# ---------------------------------------------------------------- ducto (Guía ARSH 5.1.2)
class ValvulaSeccionamiento(Base):
    nombre: str
    km: float = Field(ge=0)
    control: str | None = None  # manual / automática (SCADA)


class Cruce(Base):
    nombre: str
    tipo: str | None = None     # carretero, ferroviario, cuerpo de agua, ducto...
    km_inicio: float = Field(ge=0)
    km_fin: float = Field(ge=0)
    profundidad_m: float | None = None
    proteccion: str | None = None


class Ducto(Base):
    """Datos mínimos del ducto que pide la Guía ARSH 5.1.2 (Tablas 3, 8 y 12). atajo: un solo diámetro, espesor y presión
    por ducto; la guía los pide por segmento (Tabla 3), dividir en varios ductos o ampliar el modelo cuando haga falta."""
    nombre: str
    sustancia: str | None = None      # CAS o nombre de una sustancia del expediente
    origen: str | None = None
    destino: str | None = None
    longitud_km: float | None = Field(None, gt=0)
    diametro_in: float | None = Field(None, gt=0)
    espesor_in: float | None = Field(None, gt=0)
    presion_diseno: Presion = None
    presion_operacion: Presion = None
    recubrimiento: str | None = None
    derecho_via_ancho_m: float | None = Field(None, gt=0)
    trazo: list[VerticeGeo] = Field(default_factory=list)  # eje del ducto, WGS84
    valvulas: list[ValvulaSeccionamiento] = Field(default_factory=list)
    cruces: list[Cruce] = Field(default_factory=list)

    @model_validator(mode="after")
    def _coherente(self):
        d, o = self.presion_diseno, self.presion_operacion
        if d is not None and o is not None and o.canonica() > d.canonica() + 1e-9:
            raise ValueError(f"ducto {self.nombre}: presión de operación ({o}) mayor que la de diseño ({d})")
        if 0 < len(self.trazo) < 2:
            raise ValueError(f"ducto {self.nombre}: el trazo necesita al menos 2 vértices")
        L = self.longitud_km
        for x in [(v.nombre, v.km) for v in self.valvulas] + [(c.nombre, c.km_fin) for c in self.cruces]:
            if L is not None and x[1] > L:
                raise ValueError(f"ducto {self.nombre}: {x[0]} en el km {x[1]} fuera de la longitud ({L} km)")
        for c in self.cruces:
            if c.km_fin < c.km_inicio:
                raise ValueError(f"ducto {self.nombre}: cruce {c.nombre} con km final menor que el inicial")
        return self

    def tramos(self) -> list[tuple[float, float]]:
        """Tramos (km_ini, km_fin) entre válvulas de seccionamiento, incluidos los extremos."""
        if self.longitud_km is None:
            return []
        k = sorted({0.0, self.longitud_km, *(v.km for v in self.valvulas)})
        return list(zip(k, k[1:]))


# ---------------------------------------------------------------- proceso
_CAS = re.compile(r"^(\d{2,7})-(\d{2})-(\d)$")


def cas_valido(cas: str) -> bool:
    m = _CAS.match(cas)
    if not m:
        return False
    digitos = (m.group(1) + m.group(2))[::-1]
    return sum((i + 1) * int(d) for i, d in enumerate(digitos)) % 10 == int(m.group(3))


class Sustancia(Base):
    nombre: str | None = None
    cas: str | None = None
    inventario_maximo: Inventario = None
    estado_fisico: EstadoFisico | None = None
    presion_operacion: Presion = None
    temperatura_operacion: Temperatura = None
    densidad_kg_m3: float | None = Field(None, gt=0)
    hds: str | None = None  # archivo de la hoja de datos de seguridad

    @field_validator("cas")
    @classmethod
    def _cas(cls, v):
        if v is not None and not cas_valido(v.strip()):
            raise ValueError(f"número CAS inválido (formato o dígito verificador): {v}")
        return v.strip() if v else v

    def clave(self) -> str:
        return self.cas or normalizar_texto(self.nombre or "")


class Equipo(Base):
    tag: str
    tipo: str | None = None
    capacidad: Inventario = None
    presion_diseno: Presion = None
    presion_operacion: Presion = None
    temperatura_diseno: Temperatura = None
    temperatura_operacion: Temperatura = None
    sustancia: str | None = None  # CAS o nombre de una sustancia del expediente

    @model_validator(mode="after")
    def _diseno_mayor_que_operacion(self):
        for d, o, que in ((self.presion_diseno, self.presion_operacion, "presión"),
                          (self.temperatura_diseno, self.temperatura_operacion, "temperatura")):
            if d is not None and o is not None and o.canonica() > d.canonica() + 1e-9:
                raise ValueError(f"{self.tag}: {que} de operación ({o}) mayor que la de diseño ({d})")
        return self


class NodoProceso(Base):
    id: str
    descripcion: str | None = None
    intencion_diseno: str | None = None
    dti: str | None = None  # plano DTI/P&ID de referencia
    equipos: list[str] = Field(default_factory=list)  # TAGs


class Receptor(Base):
    nombre: str
    tipo: TipoReceptor | None = None
    lat: float | None = Field(None, ge=-90, le=90)
    lon: float | None = Field(None, ge=-180, le=180)
    distancia_m: float | None = Field(None, ge=0)
    poblacion: int | None = Field(None, ge=0)


class Permiso(Base):
    numero: str
    autoridad: Autoridad | None = None
    actividad: str | None = None
    fecha_emision: date | None = None
    vigencia: date | None = None
    capacidad_autorizada: Inventario = None


class PuestoOrganigrama(Base):
    puesto: str
    nombre: str
    reporta_a: str | None = None  # puesto del que depende; None = cabeza del organigrama


class Fechas(Base):
    elaboracion: date | None = None
    inicio_preparacion: date | None = None
    inicio_construccion: date | None = None
    inicio_operacion: date | None = None
    abandono_estimado: date | None = None
    fecha_arsh: date | None = None  # fecha del ARSH vigente de la instalación (SASISOPA elemento III, < 5 años)

    @model_validator(mode="after")
    def _orden(self):
        seq = [("inicio_preparacion", self.inicio_preparacion), ("inicio_construccion", self.inicio_construccion),
               ("inicio_operacion", self.inicio_operacion), ("abandono_estimado", self.abandono_estimado)]
        presentes = [(n, f) for n, f in seq if f is not None]
        for (n1, f1), (n2, f2) in zip(presentes, presentes[1:]):
            if f2 < f1:
                raise ValueError(f"fechas fuera de orden: {n2} ({f2}) antes de {n1} ({f1})")
        return self


# ---------------------------------------------------------------- consecuencias (H3)
class EscenarioRiesgo(Base):
    """Escenario de consecuencias por equipo/sustancia (se captura en PHAST/EFFECTS)."""
    id: str
    tipo: Literal["peor_caso", "mas_probable", "alterno"]
    tag: str
    sustancia: str
    cas: str | None = None
    estado_fisico: str | None = None
    presion_kpa: float | None = None       # manométrica (POR CONFIRMAR convención)
    temperatura_c: float | None = None
    inventario_kg: float | None = None
    diametro_equivalente_mm: float | None = None
    orificio_pct: float | None = None      # 20, 100; None = ruptura total
    diametro_orificio_mm: float | None = None
    diametro_charco_m: float | None = None
    tiempo_fuga_min: float | None = None
    # campos del Anexo 2 que el expediente aún no trae: se dejan vacíos y se reportan como faltantes
    composicion: str | None = None
    lfl_ufl: str | None = None
    idlh_tlv: str | None = None
    tipo_recipiente: str | None = None
    tipo_fuga: str | None = None
    direccion_fuga: str | None = None
    tasa_fuga_kg_s: float | None = None
    dique: str | None = None
    presion_vapor_mmhg: float | None = None


class ResultadoConsecuencia(Base):
    """Distancias (m) calculadas en PHAST/EFFECTS por una persona (HITL 3)."""
    escenario: str
    rad_5_kw_m2_m: float | None = None
    rad_1_4_kw_m2_m: float | None = None
    sob_1_psi_m: float | None = None
    sob_0_5_psi_m: float | None = None
    idlh_m: float | None = None
    tlv_m: float | None = None
    modelo: str | None = None
    rad_12_5_kw_m2_m: float | None = None
    rad_37_5_kw_m2_m: float | None = None
    sob_3_psi_m: float | None = None
    sob_10_psi_m: float | None = None
    tlv_15min_m: float | None = None
    tlv_8h_m: float | None = None
    procedencia: str
    archivo: str | None = None
    confirmado_hitl3: bool = False
    confirmado_por: str | None = None
    fecha_confirmacion: datetime | None = None


class FilaHazop(Base):
    """Desviación HAZOP confirmada en sesión (HITL 2). Frecuencia y severidad: índices de omega/arsh/escalas.json."""
    nodo: str
    desviacion: str
    causa: str
    consecuencia: str
    salvaguardas: str | None = None
    frecuencia: int = Field(ge=1)
    severidad: int = Field(ge=1)
    recomendacion: str | None = None
    receptor: str | None = None            # personal | poblacion | ambiente | instalacion_produccion
    parametro: str | None = None
    palabra_guia: str | None = None
    origen: str | None = None              # "BORRADOR IA" si lo propuso Claude; sigue siendo HITL 2
    confirmado_por: str | None = None
    fecha_confirmacion: datetime | None = None


# ---------------------------------------------------------------- expediente
class Problema(BaseModel):
    ruta: str
    mensaje: str
    severidad: Literal["error", "advertencia"] = "advertencia"


class Faltante(BaseModel):
    ruta: str
    descripcion: str
    insumo: str  # ID del insumo en omega-asea/04_insumos/insumos.md


class Expediente(Base):
    version_esquema: str = VERSION_ESQUEMA
    proyecto: Proyecto = Field(default_factory=Proyecto)
    ubicacion: Ubicacion = Field(default_factory=Ubicacion)
    sustancias: list[Sustancia] = Field(default_factory=list)
    equipos: list[Equipo] = Field(default_factory=list)
    nodos: list[NodoProceso] = Field(default_factory=list)
    receptores: list[Receptor] = Field(default_factory=list)
    permisos: list[Permiso] = Field(default_factory=list)
    organigrama: list[PuestoOrganigrama] = Field(default_factory=list)  # SASISOPA elemento 6
    fechas: Fechas = Field(default_factory=Fechas)
    procedencia: dict[str, Procedencia] = Field(default_factory=dict)
    conflictos: list[Conflicto] = Field(default_factory=list)
    escenarios: list[EscenarioRiesgo] = Field(default_factory=list)
    resultados_consecuencias: list[ResultadoConsecuencia] = Field(default_factory=list)
    hazop: list[FilaHazop] = Field(default_factory=list)
    ducto: Ducto | None = None

    @model_validator(mode="after")
    def _integridad(self):
        def dup(valores, que):
            vistos = set()
            for v in valores:
                if v in vistos:
                    raise ValueError(f"{que} duplicado: {v}")
                vistos.add(v)

        dup([e.tag for e in self.equipos], "TAG de equipo")
        dup([s.cas for s in self.sustancias if s.cas], "CAS de sustancia")
        dup([n.id for n in self.nodos], "nodo")
        dup([p.numero for p in self.permisos], "número de permiso")
        claves = self.claves_sustancia()
        for e in self.equipos:
            if e.sustancia and normalizar_texto(e.sustancia) not in claves:
                raise ValueError(f"equipo {e.tag}: sustancia {e.sustancia!r} no está en el expediente")
        if self.ducto and self.ducto.sustancia and normalizar_texto(self.ducto.sustancia) not in claves:
            raise ValueError(f"ducto {self.ducto.nombre}: sustancia {self.ducto.sustancia!r} no está en el expediente")
        tags = {e.tag for e in self.equipos}
        for n in self.nodos:
            for t in n.equipos:
                if t not in tags:
                    raise ValueError(f"nodo {n.id}: equipo {t!r} no está en el expediente")
        return self

    # -- utilidades
    def claves_sustancia(self) -> set[str]:
        c = set()
        for s in self.sustancias:
            if s.cas:
                c.add(normalizar_texto(s.cas))
            if s.nombre:
                c.add(normalizar_texto(s.nombre))
        return c

    def sustancia(self, ref: str) -> Sustancia | None:
        r = normalizar_texto(ref)
        for s in self.sustancias:
            if r in {normalizar_texto(s.cas or ""), normalizar_texto(s.nombre or "")}:
                return s
        return None

    def conflictos_pendientes(self) -> list[Conflicto]:
        return [c for c in self.conflictos if not c.resuelto]

    def confirmar(self, ruta: str, persona: str) -> None:
        """HITL 1: una persona confirma el dato de `ruta`."""
        p = self.procedencia.get(ruta) or Procedencia()
        p.confirmado_hitl1 = True
        p.confirmado_por = persona
        p.fecha_confirmacion = datetime.now()
        self.procedencia[ruta] = p

    def pendientes_hitl1(self) -> list[str]:
        return sorted(r for r, p in self.procedencia.items() if not p.confirmado_hitl1)

    # -- revisión
    def coherencia(self) -> list[Problema]:
        return verificar_coherencia(self)

    def faltantes(self, instrumento: Instrumento | str) -> list[Faltante]:
        return faltantes(self, Instrumento(instrumento))


# ---------------------------------------------------------------- coherencia
TOL_AREA = 0.02        # 2 % entre área del polígono y superficie del predio
TOL_TRAZO = 0.05     # 5 % entre la longitud del trazo (cuerdas) y la declarada
TOL_VERTICE_M = 2.0    # metros entre UTM y geográficas convertidas
FECHA_INICIO_CNE = date(2025, 5, 21)  # CNE sustituye a la CRE [F21, prensa] · POR CONFIRMAR fecha oficial


def verificar_coherencia(exp: Expediente) -> list[Problema]:
    from omega.ingesta.coordenadas import geo_a_utm, zona_utm_de_lon

    out: list[Problema] = []
    u = exp.ubicacion
    if u.poligono_utm and u.superficie_predio:
        a = u.poligono_utm.area_m2
        s = u.superficie_predio.canonica()
        if abs(a - s) / s > TOL_AREA:
            out.append(Problema(ruta="ubicacion.superficie_predio",
                                mensaje=f"área del polígono UTM {a:,.1f} m2 ≠ superficie del predio {s:,.1f} m2"))
    if u.poligono_geo:
        lon0 = u.poligono_geo.vertices[0].lon
        if u.poligono_utm and zona_utm_de_lon(lon0) != u.poligono_utm.zona:
            out.append(Problema(ruta="ubicacion.poligono_utm.zona", severidad="error",
                                mensaje=f"zona UTM declarada {u.poligono_utm.zona} pero la longitud {lon0:.5f} cae en la zona {zona_utm_de_lon(lon0)}"))
        elif u.poligono_utm:
            pu, pg = u.poligono_utm, u.poligono_geo
            if len(pu.vertices) != len(pg.vertices):
                out.append(Problema(ruta="ubicacion.poligono_geo",
                                    mensaje=f"polígono UTM con {len(pu.vertices)} vértices y geográfico con {len(pg.vertices)}"))
            else:
                for i, (vu, vg) in enumerate(zip(pu.vertices, pg.vertices)):
                    e, n, _, _ = geo_a_utm(vg.lat, vg.lon, pu.zona, pg.datum.value, pu.datum.value)
                    d = ((e - vu.este) ** 2 + (n - vu.norte) ** 2) ** 0.5
                    if d > TOL_VERTICE_M:
                        out.append(Problema(ruta=f"ubicacion.poligono_geo.vertices[{i}]", severidad="error",
                                            mensaje=f"vértice {vu.id or i + 1}: UTM y geográficas difieren {d:,.1f} m"))
    # inventario vs. capacidad de equipos
    for s in exp.sustancias:
        if s.inventario_maximo is None:
            continue
        caps = [e.capacidad for e in exp.equipos
                if e.capacidad and e.sustancia and exp.sustancia(e.sustancia) is s]
        if not caps:
            continue
        total = _a_dimension(caps, s.inventario_maximo.dimension, s.densidad_kg_m3)
        inv = s.inventario_maximo.canonica()
        if total is not None and inv > total * 1.0001:
            out.append(Problema(ruta=f"sustancias[{s.clave()}].inventario_maximo", severidad="error",
                                mensaje=f"inventario máximo de {s.nombre} ({s.inventario_maximo}) excede la capacidad de sus equipos"))
    d = exp.ducto
    if d and d.longitud_km and len(d.trazo) >= 2:
        from pyproj import Geod
        lon, lat = [v.lon for v in d.trazo], [v.lat for v in d.trazo]
        m = Geod(ellps="WGS84").line_length(lon, lat) / 1000
        if abs(m - d.longitud_km) / d.longitud_km > TOL_TRAZO:
            out.append(Problema(ruta="ducto.longitud_km",
                                mensaje=f"longitud del trazo {m:,.2f} km ≠ longitud declarada {d.longitud_km:,.2f} km"))
    for p in exp.permisos:
        if p.autoridad == Autoridad.CRE and p.fecha_emision and p.fecha_emision >= FECHA_INICIO_CNE:
            out.append(Problema(ruta=f"permisos[{p.numero}].autoridad",
                                mensaje="permiso atribuido a la CRE con fecha posterior al inicio de la CNE (verificar)"))
    return out


def _a_dimension(caps: list[Cantidad], dim: Dimension, densidad: float | None) -> float | None:
    total = 0.0
    for c in caps:
        if c.dimension == dim:
            total += c.canonica()
        elif densidad is None:
            return None
        elif dim == Dimension.masa:
            total += c.canonica() * densidad
        else:
            total += c.canonica() / densidad
    return total


# ---------------------------------------------------------------- faltantes
# (ruta, descripción, insumo, instrumentos que lo exigen) — derivado de la matriz
# insumo × documento (04_insumos §1) y de las entradas de los pipelines (03_pipelines §1).
A, M, S = Instrumento.ARSH, Instrumento.MIA, Instrumento.SASISOPA
_REQ_ESCALARES: list[tuple[str, str, str, set[Instrumento]]] = [
    ("proyecto.nombre", "Nombre del proyecto (idéntico en todo el expediente)", "I-1", {A, M, S}),
    ("proyecto.promovente", "Razón social del promovente/regulado", "D-1", {A, M, S}),
    ("proyecto.rfc", "RFC del promovente", "D-3", {A, M, S}),
    ("proyecto.domicilio", "Domicilio del promovente", "D-3", {M, S}),
    ("proyecto.correo", "Correo para notificaciones", "D-3", {M, S}),
    ("proyecto.representante_legal.nombre", "Representante legal", "D-2", {A, M, S}),
    ("proyecto.representante_legal.poder_notarial", "Poder notarial del representante", "D-2", {A, M, S}),
    ("proyecto.responsable_tecnico.nombre", "Responsable técnico", "D-6", {A, M, S}),
    ("proyecto.responsable_tecnico.cedula", "Cédula profesional del responsable técnico", "D-7", {A, M, S}),
    ("proyecto.responsable_tecnico.rfc", "RFC del responsable técnico", "D-6", {M}),
    ("proyecto.tipo_instalacion", "Tipo de instalación", "I-1", {A, M, S}),
    ("proyecto.etapa", "Etapa del proyecto (alcance del ARSH)", "I-1", {A}),
    ("ubicacion.municipio", "Municipio", "A-2", {A, M, S}),
    ("ubicacion.estado", "Entidad federativa", "A-2", {A, M, S}),
    ("ubicacion.direccion", "Dirección del sitio", "A-2", {M, S}),
    ("ubicacion.poligono_utm", "Polígono en UTM con zona y datum", "A-2", {A, M}),
    ("ubicacion.poligono_geo", "Polígono en geográficas", "A-2", {M}),
    ("ubicacion.superficie_predio", "Superficie del predio", "A-1", {A, M}),
    ("ubicacion.superficie_obra", "Superficie de obra", "A-1", {M}),
    ("fechas.inicio_preparacion", "Inicio de preparación del sitio", "I-1", {M}),
    ("fechas.inicio_construccion", "Inicio de construcción", "I-1", {M}),
    ("fechas.inicio_operacion", "Inicio de operación", "I-1", {M}),
    ("fechas.abandono_estimado", "Abandono del sitio (etapa obligatoria)", "I-1", {M}),
]
_REQ_LISTAS: list[tuple[str, str, str, set[Instrumento]]] = [
    ("sustancias", "Inventario de sustancias", "R-1", {A, M, S}),
    ("equipos", "Lista de equipos con TAG", "I-8", {A, S}),
    ("nodos", "Nodos de proceso (HAZOP)", "I-3", {A}),
    ("receptores", "Receptores vulnerables", "R-3", {A}),
    ("permisos", "Título/permiso CNE/SENER", "D-4", {S}),
]
_REQ_SUSTANCIA = {
    A: [("cas", "R-1"), ("inventario_maximo", "R-1"), ("estado_fisico", "I-9"),
        ("presion_operacion", "I-2"), ("temperatura_operacion", "I-2"), ("hds", "I-9")],
    M: [("cas", "R-1"), ("inventario_maximo", "R-1")],
    S: [("cas", "R-1"), ("inventario_maximo", "R-1"), ("hds", "I-9")],
}
_REQ_EQUIPO = {
    A: [("tipo", "I-8"), ("capacidad", "I-8"), ("presion_diseno", "I-8"), ("presion_operacion", "I-8"),
        ("temperatura_diseno", "I-8"), ("temperatura_operacion", "I-8"), ("sustancia", "I-8")],
    M: [],
    S: [("tipo", "I-8"), ("capacidad", "I-8")],
}


def _get(obj: Any, ruta: str) -> Any:
    for parte in ruta.split("."):
        obj = getattr(obj, parte, None)
        if obj is None:
            return None
    return obj


def faltantes(exp: Expediente, instrumento: Instrumento) -> list[Faltante]:
    out: list[Faltante] = []
    for ruta, desc, ins, inst in _REQ_ESCALARES:
        if instrumento in inst and _get(exp, ruta) in (None, ""):
            out.append(Faltante(ruta=ruta, descripcion=desc, insumo=ins))
    for ruta, desc, ins, inst in _REQ_LISTAS:
        if instrumento in inst and not getattr(exp, ruta):
            out.append(Faltante(ruta=ruta, descripcion=f"{desc} (al menos uno)", insumo=ins))
    for s in exp.sustancias:
        for campo, ins in _REQ_SUSTANCIA[instrumento]:
            if getattr(s, campo) is None:
                out.append(Faltante(ruta=f"sustancias[{s.clave()}].{campo}",
                                    descripcion=f"{campo} de {s.nombre or s.cas}", insumo=ins))
    for e in exp.equipos:
        for campo, ins in _REQ_EQUIPO[instrumento]:
            if getattr(e, campo) is None:
                out.append(Faltante(ruta=f"equipos[{e.tag}].{campo}", descripcion=f"{campo} del equipo {e.tag}",
                                    insumo=ins))
    if instrumento == A:
        for n in exp.nodos:
            if not n.equipos:
                out.append(Faltante(ruta=f"nodos[{n.id}].equipos", descripcion=f"equipos del nodo {n.id}", insumo="I-3"))
            if not n.dti:
                out.append(Faltante(ruta=f"nodos[{n.id}].dti", descripcion=f"DTI de referencia del nodo {n.id}",
                                    insumo="I-3"))
    if instrumento == A and (exp.proyecto.actividad == Actividad.transporte_ducto
                             or exp.proyecto.tipo_instalacion == TipoInstalacion.ducto):
        d = exp.ducto
        if d is None:
            out.append(Faltante(ruta="ducto", descripcion="Datos del ducto (Guía ARSH 5.1.2)", insumo="I-8"))
        else:
            for campo, ins in (("sustancia", "R-1"), ("origen", "I-8"), ("destino", "I-8"), ("longitud_km", "I-8"),
                               ("diametro_in", "I-8"), ("espesor_in", "I-8"), ("presion_diseno", "I-8"),
                               ("presion_operacion", "I-8"), ("derecho_via_ancho_m", "A-2"), ("trazo", "A-2"),
                               ("valvulas", "I-8"), ("cruces", "I-8")):
                if not getattr(d, campo):
                    out.append(Faltante(ruta=f"ducto.{campo}", descripcion=f"{campo} del ducto {d.nombre}", insumo=ins))
    if instrumento == S:
        for p in exp.permisos:
            if p.autoridad is None:
                out.append(Faltante(ruta=f"permisos[{p.numero}].autoridad", descripcion="autoridad emisora",
                                    insumo="D-4"))
    return out
