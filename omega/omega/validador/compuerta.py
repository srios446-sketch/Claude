"""Compuerta de exportación y reportes (Markdown y JSON)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path

from omega.expediente.modelo import Expediente

from . import reglas_bloqueadas, reglas_instrumentos, reglas_verificadas, transversales  # noqa: F401  (registran reglas)
from .base import INSTRUMENTOS, REGISTRO, Contexto, ResultadoRegla
from .calendario import Hito, calcular_calendario
from .marcadores import buscar_marcadores
from .tramite import Tramite, cargar_tramite

EXPORTAR = "EXPORTAR"
NO_EXPORTAR = "NO_EXPORTAR"


@dataclass
class Reporte:
    instrumento: str
    carpeta: str
    resultado: str
    motivos: list[str]
    resultados: list[ResultadoRegla]
    calendario: list[dict] = field(default_factory=list)
    documentos: list[str] = field(default_factory=list)
    por_confirmar: list[str] = field(default_factory=list)

    def a_dict(self) -> dict:
        return asdict(self)

    def a_json(self) -> str:
        return json.dumps(self.a_dict(), ensure_ascii=False, indent=2)

    def a_markdown(self) -> str:
        r = self.resultados
        cuenta = lambda e: sum(1 for x in r if x.estado == e)  # noqa: E731
        L = [f"# Validador cero rechazos · {self.instrumento}", "",
             f"**{self.resultado}**" + (" → se puede exportar." if self.resultado == EXPORTAR else " → no se puede ingresar todavía."),
             ""]
        if self.motivos:
            L += ["## Por qué"] + [f"→ {m}" for m in self.motivos] + [""]
        L += [f"→ PASA {cuenta('PASA')} · FALLA {cuenta('FALLA')} · ADVERTENCIA {cuenta('ADVERTENCIA')} · "
              f"NO_APLICA {cuenta('NO_APLICA')}", f"→ Carpeta: `{self.carpeta}` · documentos revisados: {len(self.documentos)}", ""]
        L += ["## Reglas", "", "| Regla | Sev. | Estado | Evidencia | Fundamento |", "|---|---|---|---|---|"]
        for x in r:
            ev = x.evidencia.replace("|", "\\|").replace("\n", " ")
            L.append(f"| {x.id} {x.titulo} | {x.severidad} | {x.estado} | {ev} | {x.fundamento} |")
        if self.calendario:
            L += ["", "## Calendario de plazos", "", "| Hito | Fecha límite | Días | Fundamento | Nota |", "|---|---|---|---|---|"]
            L += [f"| {h['nombre']} | {h['limite']} | {h['tipo']} | {h['fundamento']} | {h['nota']} |" for h in self.calendario]
        if self.por_confirmar:
            L += ["", "## Marcadores sin llenar"] + [f"→ {p}" for p in self.por_confirmar]
        L += ["", "## Siguiente paso de 2 minutos",
              "Abre las reglas en FALLA, corrige el dato en el expediente o el documento y vuelve a correr `omega validar`."
              if self.resultado == NO_EXPORTAR else "Revisa las ADVERTENCIAS (reglas bloqueadas) con una persona y exporta.", ""]
        return "\n".join(L)

    def escribir(self, destino: str | Path) -> tuple[Path, Path]:
        d = Path(destino)
        d.mkdir(parents=True, exist_ok=True)
        md, js = d / "reporte_cero_rechazos.md", d / "reporte_cero_rechazos.json"
        md.write_text(self.a_markdown(), encoding="utf-8")
        js.write_text(self.a_json(), encoding="utf-8")
        return md, js


def compuerta(expediente: Expediente, carpeta: str | Path, instrumento: str, tramite: Tramite | None = None,
              hoy: date | None = None) -> Reporte:
    instrumento = instrumento.upper()
    if instrumento not in INSTRUMENTOS:
        raise ValueError(f"instrumento desconocido: {instrumento} (válidos: {', '.join(INSTRUMENTOS)})")
    carpeta = Path(carpeta)
    ctx = Contexto(expediente, carpeta, instrumento, tramite or cargar_tramite(carpeta), hoy or date.today())
    resultados = [r.evaluar(ctx) for r in REGISTRO]
    docs = ctx.documentos
    hall = [h for h in buscar_marcadores(docs, ctx.tramite.nombres_ajenos)]
    por_confirmar = [f"{h.documento}:{h.linea} [{h.marcador}] {h.contexto}" for h in hall]
    motivos: list[str] = []
    for x in resultados:
        if x.estado == "FALLA" and x.severidad in ("P0", "P1"):
            motivos.append(f"{x.id} ({x.severidad}) FALLA: {x.evidencia[:200]}")
    if any(h.marcador == "POR CONFIRMAR" for h in hall):
        motivos.append("hay POR CONFIRMAR en documentos destinados a ingresar")
    if not docs:
        motivos.append("no hay documentos (.docx/.xlsx/.md) en la carpeta: nada que exportar")
    cal = [{"nombre": h.nombre, "limite": h.limite.isoformat(), "tipo": h.tipo, "fundamento": h.fundamento,
            "nota": h.nota} for h in calcular_calendario(instrumento, ctx.tramite, ctx.inhabiles)]
    return Reporte(instrumento, str(carpeta), NO_EXPORTAR if motivos else EXPORTAR, motivos, resultados, cal,
                   [d.relativa for d in docs], por_confirmar)
