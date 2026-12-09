"""Tipos base del validador "cero rechazos": estados, severidades, reglas y resultados."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import StrEnum
from pathlib import Path
from typing import Callable

from omega.expediente.modelo import Expediente

from .calendario import dias_inhabiles_por_defecto
from .tramite import Tramite

INSTRUMENTOS = ("MIA", "ARSH", "ERA", "PPA", "SASISOPA")
TODOS = frozenset(INSTRUMENTOS)


class Estado(StrEnum):
    PASA = "PASA"
    FALLA = "FALLA"
    NO_APLICA = "NO_APLICA"
    ADVERTENCIA = "ADVERTENCIA"  # solo reglas BLOQUEADAS o avisos: nunca cuenta como PASA


class Severidad(StrEnum):
    P0 = "P0"  # rechazo / desechamiento / negativa
    P1 = "P1"  # prevención
    P2 = "P2"
    P3 = "P3"


@dataclass
class Resultado:
    estado: Estado
    evidencia: str


def pasa(ev: str) -> Resultado:
    return Resultado(Estado.PASA, ev)


def falla(ev: str) -> Resultado:
    return Resultado(Estado.FALLA, ev)


def no_aplica(ev: str) -> Resultado:
    return Resultado(Estado.NO_APLICA, ev)


@dataclass
class Contexto:
    exp: Expediente
    carpeta: Path
    instrumento: str
    tramite: Tramite
    hoy: date = field(default_factory=date.today)
    _docs: list | None = None

    @property
    def inhabiles(self) -> set[date]:
        return dias_inhabiles_por_defecto() | set(self.tramite.dias_inhabiles)

    @property
    def documentos(self):
        if self._docs is None:
            from .documentos import leer_documentos
            self._docs = leer_documentos(self.carpeta)
        return self._docs


@dataclass
class Regla:
    id: str
    titulo: str
    instrumentos: frozenset[str]
    severidad: Severidad
    fundamento: str          # artículo + fuente
    fn: Callable[[Contexto], Resultado] | None = None
    bloqueada: str | None = None   # motivo si está BLOQUEADA

    def evaluar(self, ctx: Contexto) -> "ResultadoRegla":
        if ctx.instrumento not in self.instrumentos:
            res = no_aplica(f"no aplica al instrumento {ctx.instrumento}")
        elif self.bloqueada:
            res = Resultado(Estado.ADVERTENCIA, f"BLOQUEADA: {self.bloqueada}")
        else:
            try:
                res = self.fn(ctx)
            except Exception as e:  # una regla rota jamás debe dar PASA
                res = falla(f"error al evaluar la regla: {type(e).__name__}: {e}")
        return ResultadoRegla(self.id, self.titulo, self.severidad.value, self.fundamento,
                              res.estado.value, res.evidencia, self.bloqueada is not None)


@dataclass
class ResultadoRegla:
    id: str
    titulo: str
    severidad: str
    fundamento: str
    estado: str
    evidencia: str
    bloqueada: bool = False


REGISTRO: list[Regla] = []


def regla(id: str, titulo: str, instrumentos, severidad: Severidad, fundamento: str):
    """Decorador: registra una regla ejecutable."""
    def deco(fn):
        REGISTRO.append(Regla(id, titulo, frozenset(instrumentos), severidad, fundamento, fn))
        return fn
    return deco


def bloqueada(id: str, titulo: str, instrumentos, severidad: Severidad, fundamento: str, motivo: str) -> None:
    REGISTRO.append(Regla(id, titulo, frozenset(instrumentos), severidad, fundamento, None, motivo))
