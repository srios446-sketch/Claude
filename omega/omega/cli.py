"""Línea de comandos de O.M.E.G.A. (H2).

  omega nuevo [--nombre N] [--tipo T]          crea expediente.json vacío
  omega ingesta <carpeta>                      extrae y consolida (detecta conflictos)
  omega faltantes --instrumento ARSH|MIA|SASISOPA
  omega conflictos                             lista conflictos pendientes
  omega resolver <ID> --opcion N --persona P   HITL 1: resuelve un conflicto
  omega mia generar [--salida carpeta] [--modalidad particular|regional]  MIA (H6)
  omega resumen [--salida resumen.md]          resumen legible + coherencia
  omega app                                    abre la app local (H8)

Códigos de salida: 0 ok · 1 hay faltantes/conflictos/errores · 2 uso incorrecto.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from omega.expediente.io import NOMBRE_ARCHIVO, cargar, guardar, resumen
from omega.expediente.modelo import Expediente, Instrumento, TipoInstalacion


def _ruta(args) -> Path:
    return Path(args.expediente)


def cmd_nuevo(args) -> int:
    ruta = _ruta(args)
    if ruta.exists() and not args.forzar:
        print(f"Ya existe {ruta}. Usa --forzar para reemplazarlo.", file=sys.stderr)
        return 1
    exp = Expediente()
    if args.nombre:
        exp.proyecto.nombre = args.nombre
        exp.procedencia["proyecto.nombre"] = _captura()
    if args.tipo:
        exp.proyecto.tipo_instalacion = TipoInstalacion(args.tipo)
        exp.procedencia["proyecto.tipo_instalacion"] = _captura()
    guardar(exp, ruta)
    print(f"Expediente creado: {ruta}")
    return 0


def _captura():
    from omega.expediente.modelo import Fuente, Procedencia
    return Procedencia(fuentes=[Fuente(archivo="omega nuevo", extractor="captura")])


def cmd_ingesta(args) -> int:
    from omega.ingesta import consolidar, extraer_carpeta

    carpeta = Path(args.carpeta)
    if not carpeta.is_dir():
        print(f"No es una carpeta: {carpeta}", file=sys.stderr)
        return 2
    ruta = _ruta(args)
    exp = cargar(ruta) if ruta.exists() else Expediente()
    ext = extraer_carpeta(carpeta)
    res = consolidar(exp, ext.candidatos)
    guardar(res.expediente, ruta)
    print(f"Candidatos extraídos: {len(ext.candidatos)}")
    print(f"→ aplicados: {len(res.aplicados)}")
    print(f"→ ya presentes y coincidentes: {len(res.confirmados_por_coincidencia)}")
    print(f"→ conflictos nuevos: {len(res.conflictos_nuevos)}")
    for c in res.conflictos_nuevos:
        print(f"   {c.id} {c.campo}")
    print(f"→ rechazados por validación: {len(res.rechazados)}")
    for campo, msg in res.rechazados:
        print(f"   {campo}: {msg}")
    for a in ext.avisos:
        print(f"aviso: {a}")
    print(f"Guardado en {ruta}. Revisa `omega conflictos` y confirma los datos (HITL 1).")
    return 1 if res.conflictos_nuevos or res.rechazados else 0


def cmd_faltantes(args) -> int:
    exp = cargar(_ruta(args))
    falt = exp.faltantes(Instrumento(args.instrumento))
    if args.json:
        print(json.dumps([f.model_dump() for f in falt], ensure_ascii=False, indent=2))
    else:
        print(f"Faltantes para {args.instrumento}: {len(falt)}")
        for f in falt:
            print(f"→ [{f.insumo}] {f.ruta}: {f.descripcion}")
    return 1 if falt else 0


def cmd_conflictos(args) -> int:
    exp = cargar(_ruta(args))
    pend = exp.conflictos_pendientes()
    print(f"Conflictos pendientes: {len(pend)}")
    for c in pend:
        print(f"\n{c.id} · {c.campo} · {c.motivo}")
        for i, o in enumerate(c.opciones):
            fuentes = "; ".join(f"{f.archivo}" + (f" p.{f.pagina}" if f.pagina else "") +
                                (f" ({f.ubicacion})" if f.ubicacion else "") for f in o.fuentes)
            print(f"  [{i}] {json.dumps(o.valor, ensure_ascii=False)[:120]}  ← {fuentes}")
    if pend:
        print("\nResuelve con: omega resolver <ID> --opcion N --persona \"Nombre\"")
    return 1 if pend else 0


def cmd_resolver(args) -> int:
    from omega.ingesta import resolver_conflicto

    ruta = _ruta(args)
    exp = cargar(ruta)
    valor = json.loads(args.valor) if args.valor is not None else None
    exp = resolver_conflicto(exp, args.id, persona=args.persona, opcion=args.opcion, valor=valor)
    guardar(exp, ruta)
    print(f"{args.id} resuelto por {args.persona}.")
    return 0


def cmd_dato_poner(args) -> int:
    from omega.expediente.dato import ErrorDato, poner

    ruta = _ruta(args)
    try:
        exp, canon = poner(cargar(ruta), args.ruta, args.valor, args.persona, args.fuente, args.confirmo)
    except ErrorDato as e:
        print(f"RECHAZADO: {e}", file=sys.stderr)
        return 1
    guardar(exp, ruta)
    print(f"{canon} guardado por {args.persona}" + (" y confirmado (HITL 1)." if args.confirmo else " (sin confirmar)."))
    return 0


def cmd_dato_ver(args) -> int:
    from omega.expediente.dato import ErrorDato, ver

    try:
        valor, p = ver(cargar(_ruta(args)), args.ruta)
    except ErrorDato as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(json.dumps(valor, ensure_ascii=False, indent=2))
    if p:
        print("fuente: " + "; ".join(f"{f.archivo} ({f.ubicacion or f.extractor})" for f in p.fuentes) +
              (f" · confirmado por {p.confirmado_por}" if p.confirmado_hitl1 else " · sin confirmar"))
    return 0


def cmd_resumen(args) -> int:
    exp = cargar(_ruta(args))
    texto = resumen(exp)
    if args.salida:
        Path(args.salida).write_text(texto, encoding="utf-8")
        print(f"Resumen escrito en {args.salida}")
    else:
        print(texto)
    return 0


def cmd_sasisopa_generar(args) -> int:
    from omega.sasisopa import DatosFaltantes, generar_paquete

    try:
        r = generar_paquete(cargar(_ruta(args)), args.salida, args.regimen, logo=args.logo)
    except DatosFaltantes as e:
        print(e, file=sys.stderr)
        return 1
    print(f"{len(r['documentos'])} documentos, matriz {r['matriz']}, zip {r['zip']}")
    return 0


def cmd_sasisopa_reempaquetar(args) -> int:
    from omega.sasisopa.generador import reempaquetar

    try:
        zs = reempaquetar(args.salida)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        return 1
    print(f"{len(zs)} zip rehecho(s) en {args.salida}" if zs else f"sin Paquete_SASISOPA_*.zip en {args.salida}")
    return 0 if zs else 1


def cmd_mia_generar(args) -> int:
    from omega.mia import DatosFaltantes, generar_mia

    try:
        r = generar_mia(cargar(_ruta(args)), args.salida, modalidad=args.modalidad)
    except DatosFaltantes as e:
        print(e, file=sys.stderr)
        return 1
    print(f"MIA {r['docx']}, matriz {r['leopold']}, resumen {r['resumen']}, reporte {r['reporte']}")
    print(f"Secciones HITL: {len(r['hitl'])} · datos faltantes en el expediente: {len(r['faltantes'])} · "
          f"resumen {r['resumen_cuartillas']} cuartilla(s)")
    return 0 if r["resumen_ok"] else 1


def cmd_validar(args) -> int:
    from omega.validador import NO_EXPORTAR, compuerta

    carpeta = Path(args.carpeta)
    if not carpeta.is_dir():
        print(f"No es una carpeta: {carpeta}", file=sys.stderr)
        return 2
    ruta = Path(args.expediente)
    if not ruta.exists() and (carpeta / NOMBRE_ARCHIVO).exists():
        ruta = carpeta / NOMBRE_ARCHIVO
    if not ruta.exists():
        print(f"No existe {args.expediente}. Crea uno con `omega nuevo`.", file=sys.stderr)
        return 2
    rep = compuerta(cargar(ruta), carpeta, args.instrumento)
    if args.salida:
        md, js = rep.escribir(args.salida)
        print(f"Reportes: {md} y {js}")
    print(rep.a_json() if args.json else rep.a_markdown())
    return 1 if rep.resultado == NO_EXPORTAR else 0


def cmd_app(args) -> int:
    from streamlit.web import cli as st_cli
    sys.argv = ["streamlit", "run", str(Path(__file__).parent / "app" / "main.py"), "--browser.gatherUsageStats=false"]
    return st_cli.main()


def construir_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="omega", description="O.M.E.G.A. · expediente maestro e ingesta")
    p.add_argument("--expediente", default=NOMBRE_ARCHIVO, help="ruta de expediente.json (por defecto ./expediente.json)")
    sub = p.add_subparsers(dest="comando", required=True)

    s = sub.add_parser("nuevo", help="crea un expediente vacío")
    s.add_argument("--nombre")
    s.add_argument("--tipo", choices=[t.value for t in TipoInstalacion])
    s.add_argument("--forzar", action="store_true")
    s.set_defaults(func=cmd_nuevo)

    s = sub.add_parser("ingesta", help="extrae datos de una carpeta y los consolida")
    s.add_argument("carpeta")
    s.set_defaults(func=cmd_ingesta)

    s = sub.add_parser("faltantes", help="campos obligatorios faltantes por instrumento")
    s.add_argument("--instrumento", required=True, choices=[i.value for i in Instrumento])
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_faltantes)

    s = sub.add_parser("conflictos", help="conflictos pendientes de resolver")
    s.set_defaults(func=cmd_conflictos)

    s = sub.add_parser("resolver", help="HITL 1: resolver un conflicto")
    s.add_argument("id")
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--opcion", type=int)
    g.add_argument("--valor", help="valor JSON capturado por la persona")
    s.add_argument("--persona", required=True)
    s.set_defaults(func=cmd_resolver)

    s = sub.add_parser("dato", help="captura o consulta un campo del expediente por ruta")
    ss = s.add_subparsers(dest="subcomando", required=True)
    g = ss.add_parser("poner", help="asigna ruta.campo (listas: índice numérico, p. ej. sustancias.0.hds)")
    g.add_argument("ruta")
    g.add_argument("valor", help="texto, o JSON para números/fechas/objetos/null")
    g.add_argument("--persona", required=True)
    g.add_argument("--fuente")
    g.add_argument("--confirmo", action="store_true", help="confirma el dato (HITL 1) y permite pisar uno confirmado")
    g.set_defaults(func=cmd_dato_poner)
    g = ss.add_parser("ver", help="muestra el valor y su procedencia")
    g.add_argument("ruta")
    g.set_defaults(func=cmd_dato_ver)

    s = sub.add_parser("resumen", help="resumen legible del expediente")
    s.add_argument("--salida")
    s.set_defaults(func=cmd_resumen)

    s = sub.add_parser("validar", help="validador cero rechazos: EXPORTAR / NO_EXPORTAR")
    s.add_argument("--instrumento", required=True, choices=["MIA", "ARSH", "ERA", "PPA", "SASISOPA"])
    s.add_argument("--carpeta", required=True)
    s.add_argument("--salida", help="carpeta donde escribir reporte_cero_rechazos.md/.json")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_validar)

    s = sub.add_parser("sasisopa", help="paquete documental SASISOPA (H5)")
    ss = s.add_subparsers(dest="subcomando", required=True)
    g = ss.add_parser("generar", help="genera .docx, matriz .xlsx y .zip")
    g.add_argument("--regimen", required=True, choices=["comercial", "industrial"])
    g.add_argument("--salida", default="sasisopa_salida")
    g.add_argument("--logo")
    g.set_defaults(func=cmd_sasisopa_generar)
    g = ss.add_parser("reempaquetar", help="rehace el .zip con los documentos ya completados a mano")
    g.add_argument("--salida", default="sasisopa_salida")
    g.set_defaults(func=cmd_sasisopa_reempaquetar)
    s = sub.add_parser("app", help="abre la app local (H8)")
    s.set_defaults(func=cmd_app)
    s = sub.add_parser("mia", help="MIA-P sector hidrocarburos (H6)")
    ss = s.add_subparsers(dest="subcomando", required=True)
    g = ss.add_parser("generar", help="genera .docx, matriz de Leopold .xlsx, resumen, SHP/KML y reporte HITL")
    g.add_argument("--salida", default="mia_salida")
    g.add_argument("--modalidad", choices=("particular", "regional"), help="si falta: tramite.json de la salida; si no, particular")
    g.set_defaults(func=cmd_mia_generar)
    from omega.consecuencias.comandos import registrar as _h3
    _h3(sub)  # H3 consecuencias
    from omega.arsh.comandos import registrar as _h4
    _h4(sub)  # H4 ARSH/PPA
    return p


def main(argv: list[str] | None = None) -> int:
    args = construir_parser().parse_args(argv)
    if args.comando not in ("nuevo", "ingesta", "validar", "app") and not Path(args.expediente).exists():
        print(f"No existe {args.expediente}. Crea uno con `omega nuevo`.", file=sys.stderr)
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
