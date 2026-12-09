"""Subcomandos H3: omega escenarios exportar | omega resultados importar <archivo> | omega verificar."""
from __future__ import annotations

import sys
from pathlib import Path

from omega.expediente.io import cargar, guardar


def _pares(items: list[str] | None) -> dict[str, float]:
    out = {}
    for it in items or []:
        tag, _, v = it.partition("=")
        out[tag.strip()] = float(v)
    return out


def cmd_escenarios_exportar(args) -> int:
    from .escenarios import exportar_excel, faltantes_anexo2, generar_escenarios
    exp = cargar(args.expediente)
    # conserva los escenarios del HAZOP (HZ-*): regenerar no debe borrar trabajo confirmado en HITL 2
    antes = {e.id: e for e in exp.escenarios}
    exp.escenarios = [e for e in exp.escenarios if e.id.startswith("HZ-")] + generar_escenarios(exp, _pares(args.diametro_mm), _pares(args.charco_m))
    ahora = {e.id: e for e in exp.escenarios}
    for r in exp.resultados_consecuencias:  # un radio confirmado de un escenario cambiado o ausente no se puede usar
        if r.confirmado_hitl3 and ahora.get(r.escenario) != antes.get(r.escenario):
            r.confirmado_hitl3 = False
            print(f"AVISO: escenario {r.escenario} cambió o ya no existe; su resultado HITL 3 quedó invalidado (reimportar y reconfirmar).", file=sys.stderr)
    guardar(exp, args.expediente)
    ruta = exportar_excel(exp.escenarios, args.salida)
    print(f"{len(exp.escenarios)} escenarios → {ruta} (para captura en PHAST/EFFECTS; POR CONFIRMAR plantilla de importación)")
    for campo, ids in faltantes_anexo2(exp.escenarios).items():
        print(f"FALTANTE Anexo 2: {campo} ({len(ids)} de {len(exp.escenarios)} escenarios; celda vacía)", file=sys.stderr)
    return 0


def cmd_resultados_importar(args) -> int:
    from .resultados import ErrorResultados, importar
    exp = cargar(args.expediente)
    ok = args.confirmo
    if not ok and sys.stdin.isatty():
        ok = input(f"HITL 3: ¿{args.persona} confirma que estos resultados salen de PHAST/EFFECTS? [s/N] ").strip().lower() == "s"
    try:
        exp = importar(exp, args.archivo, args.persona, confirmado=ok, software=args.software)
    except ErrorResultados as e:
        print(f"RECHAZADO: {e}", file=sys.stderr)
        return 1
    guardar(exp, args.expediente)
    print(f"Resultados guardados: {len(exp.resultados_consecuencias)} (procedencia: {args.software}, capturado por {args.persona}).")
    return 0


def cmd_verificar(args) -> int:
    from .verificador import verificar
    filas = verificar(cargar(args.expediente))
    for f in filas:
        d = "" if f.dif_pct is None else f"{f.dif_pct:+.0f} %"
        v = "" if f.verificador_m is None else f"{f.verificador_m:.1f}"
        print(f"→ {f.escenario} · {f.metrica}: PHAST/EFFECTS {f.importado_m:.1f} m · verificador {v} m {d} · {f.estado} ({f.modelo})")
    n = sum(f.estado == "REVISAR" for f in filas)
    print(f"{len(filas)} comparaciones; REVISAR: {n} (el verificador no corrige nada).")
    return 1 if n else 0


def registrar(sub) -> None:
    e = sub.add_parser("escenarios", help="escenarios de consecuencias (H3)").add_subparsers(dest="accion", required=True)
    s = e.add_parser("exportar", help="genera escenarios y el Excel para captura en PHAST/EFFECTS")
    s.add_argument("--salida", default="escenarios_phast.xlsx")
    s.add_argument("--diametro-mm", action="append", metavar="TAG=mm", help="diámetro equivalente del equipo")
    s.add_argument("--charco-m", action="append", metavar="TAG=m", help="diámetro de charco")
    s.set_defaults(func=cmd_escenarios_exportar)
    r = sub.add_parser("resultados", help="resultados de PHAST/EFFECTS (H3)").add_subparsers(dest="accion", required=True)
    s = r.add_parser("importar", help="importa Excel/CSV de resultados (HITL 3)")
    s.add_argument("archivo")
    s.add_argument("--persona", required=True, help="quién corrió PHAST/EFFECTS")
    s.add_argument("--software", default="PHAST/EFFECTS")
    s.add_argument("--confirmo", action="store_true", help="confirmación humana HITL 3")
    s.set_defaults(func=cmd_resultados_importar)
    s = sub.add_parser("verificar", help="verifica resultados importados con el motor propio (±20 %)")
    s.set_defaults(func=cmd_verificar)
