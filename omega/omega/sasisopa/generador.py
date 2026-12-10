"""Generador del paquete SASISOPA: .docx + matriz .xlsx + .zip. Falla si falta un dato obligatorio."""
from __future__ import annotations

import json
import re

from omega.expediente.modelo import normalizar_texto
import zipfile
from datetime import date
from pathlib import Path

from docx import Document
from docxtpl import DocxTemplate
from jinja2 import Environment, StrictUndefined
from openpyxl import Workbook
from openpyxl.styles import Font

from omega.expediente.modelo import Expediente, Instrumento

from .plantillas import PENDIENTE, construir_plantilla

REGIMENES = {"comercial": "DACG de expendio y distribución al público (DOF 16-06-2017, mod. 02-08-2018)",
             "industrial": "DACG industrial (DOF 13-05-2016, última reforma 04-05-2020)"}
PI = {"codigo": "PI-00", "tipo": "programa", "titulo": "Programa de Implementación del Sistema de Administración",
      "fundamento": {"industrial": "DACG industrial art. 17 fr. II; Anexos III y IV, apartado B",
                     "comercial": "DACG comercial art. 8 fr. III; Anexo II, columna A"}}
PROHIBIDOS = ("{{", "}}", "{%", "%}", "POR CONFIRMAR", "XXXX", "a verificar")


class DatosFaltantes(ValueError):
    def __init__(self, faltantes: list[str]):
        self.faltantes = faltantes
        super().__init__("Faltan datos obligatorios para el SASISOPA:\n- " + "\n- ".join(faltantes))


def cargar_catalogo() -> dict:
    return json.loads((Path(__file__).with_name("catalogo.json")).read_text(encoding="utf-8"))


def cargar_anexos() -> dict:
    """Texto de los Anexos de las DACG (documento puente y Programa de Implementación)."""
    return json.loads((Path(__file__).with_name("anexos_dacg.json")).read_text(encoding="utf-8"))


def _regla(exp: Expediente, cat: dict) -> tuple[dict | None, str]:
    """Regla de régimen: por actividad (si está) o por tipo de instalación. Devuelve (regla, etiqueta)."""
    tipo, act = exp.proyecto.tipo_instalacion, exp.proyecto.actividad
    if act:
        r = cat["regimen_por_actividad"][act.value]
        if "por_tipo" in r:
            r = r["por_tipo"].get(tipo.value if tipo else "", r["otro_tipo"])
        return r, f"actividad {act.value}"
    return (cat["regimen_por_tipo"].get(tipo.value) if tipo else None), f"tipo de instalación {tipo.value if tipo else ''}"


def _validar_regimen(exp: Expediente, regimen: str, cat: dict) -> None:
    """El régimen debe corresponder a la actividad (o al tipo de instalación): DACG ind. art. 2; com. art. 3. Dato en catalogo.json."""
    r, que = _regla(exp, cat)
    if r is None:
        return  # sin tipo ni actividad: lo reporta exp.faltantes
    if r["regimen"] not in REGIMENES:
        raise DatosFaltantes([f"{que}: régimen {r['regimen']} ({r['fuente']}); "
                              "confirma con ASEA cuál DACG aplica antes de generar"])
    if r["regimen"] != regimen:
        eq = f"; {r['equivalencia']}" if r.get("equivalencia") else ""
        raise DatosFaltantes([f"régimen {regimen!r} no corresponde a {que}: aplica {r['regimen']!r} ({r['fuente']}{eq})"])


def _slug(s: str) -> str:
    s = re.sub(r"[^\w]+", "_", normalizar_texto(s), flags=re.ASCII).strip("_")  # "Política" → "politica", no "pol_tica"
    return s[:60]


def _verificar(exp: Expediente, fecha: date) -> None:
    f = [f"{x.ruta}: {x.descripcion}" for x in exp.faltantes(Instrumento.SASISOPA)]
    f += [f"conflicto sin resolver: {c.id} ({c.campo})" for c in exp.conflictos_pendientes()]
    a = exp.fechas.fecha_arsh
    if a is None:
        f.append("fechas.fecha_arsh (fecha del ARSH vigente, elemento III)")
    elif (fecha - a).days >= 1826:  # atajo: 5 años = 1826 días, error de ±1 día en bisiestos
        f.append(f"fechas.fecha_arsh: ARSH vencido ({a:%d/%m/%Y}), tiene 5 años o más; actualizarlo")
    for s in exp.sustancias:
        if s.estado_fisico is None:
            f.append(f"sustancias[{s.clave()}].estado_fisico")
    for p in exp.permisos:
        if p.vigencia is None:
            f.append(f"permisos[{p.numero}].vigencia")
        if p.actividad is None:
            f.append(f"permisos[{p.numero}].actividad")
    for e in exp.equipos:
        if e.sustancia is None:
            f.append(f"equipos[{e.tag}].sustancia")
    if f:
        raise DatosFaltantes(f)


def _contexto(exp: Expediente, regimen: str, fecha: date) -> dict:
    p, u = exp.proyecto, exp.ubicacion
    ubic = ", ".join(x for x in (p.domicilio or u.direccion, u.localidad, u.municipio, u.estado) if x)
    sust = [{"nombre": s.nombre or s.cas, "cas": s.cas, "estado": s.estado_fisico.value.replace("_", " "),
             "inventario": str(s.inventario_maximo), "hds": s.hds} for s in exp.sustancias]
    inv = {(s.nombre or "").lower(): str(s.inventario_maximo) for s in exp.sustancias}
    equipos = [{"tag": e.tag, "tipo": e.tipo, "capacidad": str(e.capacidad),
                "sustancia": exp.sustancia(e.sustancia).nombre or e.sustancia} for e in exp.equipos]
    riesgos = [{"tag": e["tag"], "sustancia": e["sustancia"], "inventario": inv.get(e["sustancia"].lower(), "no declarado")}
               for e in equipos]
    org = [{"puesto": f"{p.representante_legal.cargo or 'Representante legal'} (alta dirección)",
            "nombre": p.representante_legal.nombre, "reporta_a": "—"},
           {"puesto": "Responsable técnico del SASISOPA", "nombre": p.responsable_tecnico.nombre,
            "reporta_a": p.representante_legal.cargo or "Representante legal"}]
    org += [{"puesto": o.puesto, "nombre": o.nombre, "reporta_a": o.reporta_a or "—"} for o in exp.organigrama]
    return {
        "reg": {"promovente": p.promovente, "rfc": p.rfc, "domicilio": p.domicilio, "instalacion": p.nombre,
                "tipo": p.tipo_instalacion.value.replace("_", " "), "etapa": p.etapa or "operación",
                "ubicacion": ubic, "fecha": fecha.strftime("%d/%m/%Y"),
                "representante_legal": p.representante_legal.nombre,
                "cargo_rep": p.representante_legal.cargo or "representante legal",
                "responsable_tecnico": p.responsable_tecnico.nombre, "cedula": p.responsable_tecnico.cedula,
                "regimen_texto": REGIMENES[regimen]},
        "sustancias": sust, "equipos": equipos, "riesgos": riesgos, "organigrama": org,
        "receptores": [{"nombre": r.nombre, "tipo": r.tipo.value if r.tipo else "no declarado",
                        "distancia": f"{r.distancia_m:g}" if r.distancia_m is not None else "no declarada"}
                       for r in exp.receptores],
        "permisos": [{"numero": x.numero, "autoridad": x.autoridad.value, "actividad": x.actividad,
                      "vigencia": x.vigencia.strftime("%d/%m/%Y")} for x in exp.permisos],
    }


def _texto_docx(ruta: Path) -> str:
    d = Document(ruta)
    partes = [p.text for p in d.paragraphs]

    def tablas(ts):
        for t in ts:
            for row in t.rows:
                for c in row.cells:
                    partes.append(c.text)
                    tablas(c.tables)
    tablas(d.tables)
    for s in d.sections:
        partes += [p.text for p in s.header.paragraphs + s.footer.paragraphs]
        tablas(s.header.tables)
    return "\n".join(partes)


def _poner_logo(ruta: Path, logo: Path) -> None:
    from docx.shared import Cm
    d = Document(ruta)
    celda = d.sections[0].header.tables[0].rows[0].cells[0]
    celda.paragraphs[0].add_run().add_picture(str(logo), height=Cm(1.2))
    d.save(ruta)


def generar_paquete(expediente: Expediente, carpeta_salida, regimen: str, *, logo=None,
                    fecha: date | None = None) -> dict:
    """Genera .docx, matriz .xlsx y .zip. Devuelve {'documentos': [...], 'matriz': Path, 'zip': Path}.

    El organigrama sale de expediente.organigrama (se captura con `omega dato poner organigrama '[{...}]'`).
    """
    if regimen not in REGIMENES:
        raise ValueError(f"régimen inválido: {regimen!r} (comercial|industrial)")
    fecha = fecha or expediente.fechas.elaboracion or date.today()
    _verificar(expediente, fecha)
    cat = cargar_catalogo()
    _validar_regimen(expediente, regimen, cat)
    anexos = cargar_anexos()
    ctx = _contexto(expediente, regimen, fecha)
    clave = "comercial" if regimen == "comercial" else "industrial"
    resp = expediente.proyecto.responsable_tecnico.nombre
    ctx["pi"] = [{"ref": f"{f['ref']}, ap. {a['apartado']}.{x['n']}", "actividad": x["texto"], "responsable": resp,
                  "inicio": PENDIENTE, "termino": PENDIENTE, "evidencia": PENDIENTE}
                 for f in anexos["programa"][clave] for a in f["apartados"] for x in a["actividades"]]
    ctx["pi_plazo"] = ("Plazo máximo de ejecución: dos años (DACG industrial art. 17 fr. II)." if clave == "industrial"
                       else "Plazo de ejecución: el que fije este Programa y evalúe el Tercero autorizado (DACG comercial art. 8 fr. III).")
    salida = Path(carpeta_salida)
    salida.mkdir(parents=True, exist_ok=True)
    env = Environment(undefined=StrictUndefined, autoescape=True)

    docs = [("Política y manual", None, {"codigo": "P-00", "tipo": "politica",
             "titulo": "Política de seguridad industrial, seguridad operativa y protección ambiental"}),
            ("Política y manual", None, {"codigo": "M-00", "tipo": "manual", "titulo": "Manual del sistema SASISOPA"})]
    for el in cat["elementos"]:
        if el["numero"] == 1:
            docs[0] = (el, el, el["documentos"][0])  # la política es el documento del elemento I
            continue
        docs += [(el, el, d) for d in el["documentos"]]
    docs = [docs[0], docs[1]] + docs[2:] + [("PI", None, PI)]  # manual tras la política; Programa al final

    def fund(el):
        f = el["fundamento"]
        return f"{f['ley']}; {f[clave]}"

    ctx["matriz"] = [{"elemento": f"{el['numero']}. {el['nombre']}", "documento": f"{d['codigo']} {d['titulo']}",
                      "fundamento": fund(el)} for el in cat["elementos"] for d in el["documentos"]]
    ctx["matriz"].insert(1, {"elemento": "Sistema (todos)", "documento": "M-00 Manual del sistema SASISOPA",
                             "fundamento": f"Ley ASEA art. 13; {cat['fundamento_regimen'][clave]}"})
    ctx["matriz"].append({"elemento": "Implementación", "documento": f"{PI['codigo']} {PI['titulo']}",
                          "fundamento": PI["fundamento"][clave]})
    malos = [m for m in PROHIBIDOS if any(m in x["fundamento"] for x in ctx["matriz"])]
    if malos:
        raise DatosFaltantes([f"matriz: fundamento sin confirmar {malos} (régimen {regimen})"])
    archivos, filas = [], []
    for _, el, d in docs:
        nombre = f"{d['codigo']}_{_slug(d['titulo'])}.docx"
        ruta = salida / nombre
        elctx = None
        if el:
            elctx = {"numero": el["numero"], "fraccion": el["fraccion_ley_art13"], "nombre": el["nombre"],
                     "fundamento": fund(el), "evidencia": el["evidencia_minima"], "bloques": el["bloques"]}
        tpl = DocxTemplate(construir_plantilla(elctx or {"bloques": []}, d))
        tpl.render({**ctx, "el": elctx, "doc": {"codigo": d["codigo"], "titulo": d["titulo"], "version": "1.0"}}, env)
        tpl.save(ruta)
        if logo:
            _poner_logo(ruta, Path(logo))
        txt = _texto_docx(ruta)
        malos = [m for m in PROHIBIDOS if m in txt]
        if malos:
            raise DatosFaltantes([f"{nombre}: marcador sin llenar {malos}"])
        archivos.append(ruta)
        filas.append((el, d, nombre))

    matriz = salida / "Matriz_cumplimiento_SASISOPA.xlsx"
    wb = Workbook()
    ws = wb.active
    ws.title = "Matriz"
    ws.append(["N.", "Fracción art. 13", "Elemento", "Código", "Documento", "Tipo", "Archivo", "Fundamento",
               "Campos del expediente", "Estado de revisión"])
    for c in ws[1]:
        c.font = Font(bold=True)
    for el, d, nombre in filas:
        if el is None:
            fund_d = PI["fundamento"][clave] if d is PI else f"Ley ASEA art. 13; {cat['fundamento_regimen'][clave]}"
            ws.append(["—", "—", "Sistema", d["codigo"], d["titulo"], d["tipo"], nombre, fund_d, "proyecto.*", PENDIENTE])
        else:
            ws.append([el["numero"], el["fraccion_ley_art13"], el["nombre"], d["codigo"], d["titulo"], d["tipo"],
                       nombre, fund(el), ", ".join(el["campos_expediente"]), PENDIENTE])
    # documento puente (Anexo II): una fila por numeral; vale para ambos regímenes (ind. Anexo II; com. Anexo II col. B)
    wp = wb.create_sheet("Documento puente")
    wp.append(["Elemento", "Apartado Anexo II", "Numeral", "Requisito (texto de la DACG)", "Documento del regulado",
               "Archivo", "Tomo/Sección/Página donde se puede consultar la información"])
    for c in wp[1]:
        c.font = Font(bold=True)
    apartados = {a["apartado"]: a for a in anexos["anexo_ii"][clave]}
    for el, d, nombre in filas:
        if el is None or d is not el["documentos"][0]:
            continue
        a = apartados[anexos["elemento_apartado"][str(el["numero"])]]
        sec = "Compromisos de la alta dirección" if el["numero"] == 1 else "4. Desarrollo técnico"
        for x in a["numerales"]:
            wp.append([f"{el['numero']}. {el['nombre']}", f"{a['apartado']}. {a['titulo']}", x["n"], x["texto"],
                       f"{d['codigo']} {d['titulo']}", nombre, f"{d['codigo']} / sección «{sec}» / p. {PENDIENTE}"])
    for col, w in zip("ABCDEFGHIJ", (5, 10, 40, 9, 55, 12, 45, 70, 40, 18)):
        ws.column_dimensions[col].width = w
    wb.save(matriz)

    zpath = salida / f"Paquete_SASISOPA_{regimen}.zip"
    _zip(zpath, [*archivos, matriz])
    return {"documentos": archivos, "matriz": matriz, "zip": zpath}


def _zip(zpath: Path, archivos) -> None:
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for a in archivos:
            z.write(a, a.name)


def reempaquetar(carpeta) -> list[Path]:
    """Rehace cada Paquete_SASISOPA_*.zip con los .docx/.xlsx actuales de la carpeta (tras completar a mano)."""
    carpeta = Path(carpeta)
    zips = sorted(carpeta.glob("Paquete_SASISOPA_*.zip"))
    for zp in zips:
        with zipfile.ZipFile(zp) as z:
            nombres = z.namelist()
        faltan = [n for n in nombres if not (carpeta / n).exists()]
        if faltan:  # no perder documentos: si alguno ya no está en la carpeta, no se toca el zip
            raise FileNotFoundError(f"{zp.name}: faltan en la carpeta {', '.join(faltan)}")
        _zip(zp, [carpeta / n for n in nombres])
    return zips
