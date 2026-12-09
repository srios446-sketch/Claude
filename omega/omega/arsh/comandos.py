"""Subcomandos H4: omega arsh hazop-plantilla | hazop-importar | generar · omega ppa generar."""
from __future__ import annotations

import sys

from omega.expediente.io import cargar, guardar


def cmd_plantilla(args) -> int:
    from .hazop import plantilla
    print(f"Plantilla HAZOP → {plantilla(cargar(args.expediente), args.salida)} (escalas POR CONFIRMAR en omega/arsh/escalas.json)")
    return 0


def cmd_borrador(args) -> int:
    from .borrador import ErrorBorrador, borrador_hazop
    from .hazop import plantilla
    exp = cargar(args.expediente)
    try:
        filas = borrador_hazop(exp)
    except ErrorBorrador as e:
        print(f"NO SE GENERÓ: {e}", file=sys.stderr)
        return 1
    print(f"Borrador HAZOP ({len(filas)} filas, BORRADOR IA) → {plantilla(exp, args.salida, filas=filas)}. "
          "Nada está confirmado: la sesión lo revisa y se importa con hazop-importar (HITL 2).")
    return 0


def cmd_importar(args) -> int:
    from .hazop import ErrorHazop, importar
    exp = cargar(args.expediente)
    ok = args.confirmo
    if not ok and sys.stdin.isatty():
        ok = input(f"HITL 2: ¿{args.persona} confirma que esta tabla sale de la sesión HAZOP? [s/N] ").strip().lower() == "s"
    try:
        exp = importar(exp, args.archivo, args.persona, confirmado=ok)
    except ErrorHazop as e:
        print(f"RECHAZADO: {e}", file=sys.stderr)
        return 1
    guardar(exp, args.expediente)
    print(f"HAZOP guardado: {len(exp.hazop)} desviaciones, {sum(e.id.startswith('HZ-') for e in exp.escenarios)} escenarios de riesgo alto/crítico.")
    return 0


def _generar(fn):
    def cmd(args) -> int:
        from .hazop import ErrorHazop, escalas
        from .radios import SinResultadosConfirmados
        from omega.sasisopa.generador import DatosFaltantes
        try:
            esc = escalas(args.escalas) if args.escalas else None
            r = fn(cargar(args.expediente), args.salida, escalas=esc)
        except (DatosFaltantes, SinResultadosConfirmados, ErrorHazop) as e:
            print(f"NO SE GENERÓ: {e}", file=sys.stderr)
            return 1
        print(f"{r['docx']} · reporte {r['reporte']} · secciones HITL: {len(r['hitl'])} · datos faltantes: {len(r['faltantes'])}")
        return 0
    return cmd


def registrar(sub) -> None:
    from .generador import generar_arsh, generar_ppa
    a = sub.add_parser("arsh", help="ARSH/ERA (H4)").add_subparsers(dest="accion", required=True)
    s = a.add_parser("hazop-plantilla", help="plantilla .xlsx para la sesión HAZOP")
    s.add_argument("--salida", default="hazop_plantilla.xlsx")
    s.set_defaults(func=cmd_plantilla)
    s = a.add_parser("hazop-borrador", help="borrador HAZOP con Claude (requiere ANTHROPIC_API_KEY; HITL 2 sigue obligatorio)")
    s.add_argument("--salida", default="hazop_borrador.xlsx")
    s.set_defaults(func=cmd_borrador)
    s = a.add_parser("hazop-importar", help="importa el HAZOP llenado (HITL 2)")
    s.add_argument("archivo")
    s.add_argument("--persona", required=True, help="quién facilitó la sesión")
    s.add_argument("--confirmo", action="store_true", help="confirmación humana HITL 2")
    s.set_defaults(func=cmd_importar)
    s = a.add_parser("generar", help="genera ARSH/ERA .docx, KML/SHP de radios y reporte HITL")
    s.add_argument("--salida", default="arsh_salida")
    s.add_argument("--escalas", help="JSON de escalas/matriz de riesgo propio (misma forma que escalas.json)")
    s.set_defaults(func=_generar(generar_arsh))
    p = sub.add_parser("ppa", help="Programa para la Prevención de Accidentes (H4)").add_subparsers(dest="accion", required=True)
    s = p.add_parser("generar", help="genera el PPA .docx y reporte HITL")
    s.add_argument("--salida", default="ppa_salida")
    s.add_argument("--escalas", help="JSON de escalas/matriz de riesgo propio (misma forma que escalas.json)")
    s.set_defaults(func=_generar(generar_ppa))
