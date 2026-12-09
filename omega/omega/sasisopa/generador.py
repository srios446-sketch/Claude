"""Generador del paquete SASISOPA: .docx + matriz .xlsx + .zip. Falla si falta un dato obligatorio."""
from __future__ import annotations

import json
import re
import zipfile
from datetime import date
from pathlib import Path

from docx import Document
from docxtpl import DocxTemplate
from jinja2 import Environment, StrictUndefined
from openpyxl import Workbook
from openpyxl.styles import Font

from omega.expediente.modelo import Expediente, Instrumento

from .plantillas import construir_plantilla

REGIMENES = {"comercial": "DACG de expendio y distribución al público (F19)",
             "industrial": "DACG industrial (F18)"}
PROHIBIDOS = ("{{", "}}", "{%", "%}", "POR CONFIRMAR", "XXXX", "a verificar")


class DatosFaltantes(ValueError):
    def __init__(self, faltantes: list[str]):
        self.faltantes = faltantes
        super().__init__("Faltan datos obligatorios para el SASISOPA:\n- " + "\n- ".join(faltantes))


def cargar_catalogo() -> dict:
    return json.loads((Path(__file__).with_name("catalogo.json")).read_text(encoding="utf-8"))


def _slug(s: str) -> str:
    s = re.sub(r"[^\w]+", "_", s.lower(), flags=re.ASCII).strip("_")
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


def _contexto(exp: Expediente, regimen: str, organigrama, fecha: date) -> dict:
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
            "nombre": p.representante_legal.nombre},
           {"puesto": "Responsable técnico del SASISOPA", "nombre": p.responsable_tecnico.nombre}]
    org += [{"puesto": o["puesto"], "nombre": o["nombre"]} for o in (organigrama or [])]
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
                    organigrama: list[dict] | None = None, fecha: date | None = None) -> dict:
    """Genera .docx, matriz .xlsx y .zip. Devuelve {'documentos': [...], 'matriz': Path, 'zip': Path}.

    organigrama: puestos adicionales [{'puesto':..., 'nombre':...}] (no existen en el expediente).
    """
    if regimen not in REGIMENES:
        raise ValueError(f"régimen inválido: {regimen!r} (comercial|industrial)")
    fecha = fecha or expediente.fechas.elaboracion or date.today()
    _verificar(expediente, fecha)
    cat = cargar_catalogo()
    ctx = _contexto(expediente, regimen, organigrama, fecha)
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
    # manual primero tras la política
    docs = [docs[0], docs[1]] + docs[2:]
    clave = "comercial" if regimen == "comercial" else "industrial"

    def fund(el):
        f = el["fundamento"]
        return f"{f['ley']}; {f[clave]}"

    ctx["matriz"] = [{"elemento": f"{el['numero']}. {el['nombre']}", "documento": f"{d['codigo']} {d['titulo']}",
                      "fundamento": fund(el)} for el in cat["elementos"] for d in el["documentos"]]
    ctx["matriz"].insert(1, {"elemento": "Sistema (todos)", "documento": "M-00 Manual del sistema SASISOPA",
                             "fundamento": f"Ley ASEA art. 13 [F21]; {cat['fundamento_regimen'][clave]}"})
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
            ws.append(["—", "—", "Sistema", d["codigo"], d["titulo"], d["tipo"], nombre,
                       f"Ley ASEA art. 13 [F21]; {cat['fundamento_regimen'][clave]}", "proyecto.*", "Pendiente HITL 4"])
        else:
            ws.append([el["numero"], el["fraccion_ley_art13"], el["nombre"], d["codigo"], d["titulo"], d["tipo"],
                       nombre, fund(el), ", ".join(el["campos_expediente"]), "Pendiente HITL 4"])
    if regimen == "industrial":  # documento puente (Anexo II, F18 art. 8 fr. III): elemento -> Anexo I -> documento
        wp = wb.create_sheet("Documento puente")
        wp.append(["Elemento", "Requisito Anexo I (F18)", "Documento del regulado", "Archivo"])
        for c in wp[1]:
            c.font = Font(bold=True)
        for el, d, nombre in filas:
            if el is not None:
                wp.append([f"{el['numero']}. {el['nombre']}", el["fundamento"]["industrial"],
                           f"{d['codigo']} {d['titulo']}", nombre])
    for col, w in zip("ABCDEFGHIJ", (5, 10, 40, 9, 55, 12, 45, 70, 40, 18)):
        ws.column_dimensions[col].width = w
    wb.save(matriz)

    zpath = salida / f"Paquete_SASISOPA_{regimen}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for a in [*archivos, matriz]:
            z.write(a, a.name)
    return {"documentos": archivos, "matriz": matriz, "zip": zpath}
