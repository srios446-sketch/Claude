"""Pruebas del validador cero rechazos. Todo es PROYECTO FICTICIO (datos sintéticos)."""

from datetime import date

import pytest
import sinteticos as S

from omega.cli import main
from omega.expediente.modelo import Expediente
from omega.validador import REGISTRO, compuerta
from omega.validador.calendario import avisos_calendario, dias_inhabiles_por_defecto, primer_tercio, sumar_dias
from omega.validador.reglas_verificadas import nivel_lfd
from omega.validador.tramite import Tramite

NOMBRE = S.NOMBRE
DOC = f"""PROYECTO FICTICIO
Proyecto: {NOMBRE}
Superficie del predio: 2,000.00 m2
Superficie de obra: 1,450.00 m2
Inventario máximo de Gasolina: 60,000 kg
V1 | 580000.00 | 2100000.00
"""
ING = "2027-02-01"  # lunes


def q(v, u):
    return {"valor": v, "unidad": u}


def hacer_exp(**cambios) -> Expediente:
    geo = [{"id": i, "lat": la, "lon": lo} for i, la, lo in S.vertices_geo()]
    utm = [{"id": i, "este": e, "norte": n} for i, e, n in S.VERTICES_UTM]
    d = {
        "proyecto": {"nombre": NOMBRE, "promovente": S.PROMOVENTE, "rfc": S.RFC, "domicilio": "Calle Ficticia 1",
                     "correo": "ficticio@example.com", "tipo_instalacion": "estacion_servicio", "etapa": "operacion",
                     "representante_legal": {"nombre": S.REPRESENTANTE, "poder_notarial": "Escritura ficticia 1"},
                     "responsable_tecnico": {"nombre": S.RESPONSABLE, "cedula": S.CEDULA, "rfc": S.RFC}},
        "ubicacion": {"direccion": "Calle Ficticia 1", "municipio": "Municipio Ficticio", "estado": "Estado Ficticio",
                      "poligono_utm": {"zona": 14, "datum": "WGS84", "vertices": utm + utm[:1]},
                      "poligono_geo": {"vertices": geo + geo[:1]},
                      "superficie_predio": q(2000, "m2"), "superficie_obra": q(1450, "m2")},
        "sustancias": [{"nombre": "Gasolina", "cas": "86290-81-5", "inventario_maximo": q(60000, "kg"),
                        "estado_fisico": "liquido", "presion_operacion": q(50, "kPa"),
                        "temperatura_operacion": q(25, "°C"), "hds": "hds.pdf"}],
        "equipos": [{"tag": "TQ-01", "tipo": "Tanque", "capacidad": q(60000, "kg"), "presion_diseno": q(350, "kPa"),
                     "presion_operacion": q(50, "kPa"), "temperatura_diseno": q(50, "°C"),
                     "temperatura_operacion": q(25, "°C"), "sustancia": "Gasolina"}],
        "nodos": [{"id": "N1", "equipos": ["TQ-01"], "dti": "DTI-1"}],
        "receptores": [{"nombre": "Escuela Ficticia"}],
        "permisos": [{"numero": "PL/FICTICIO/1", "autoridad": "CNE"}],
        "fechas": {"inicio_preparacion": "2027-03-01", "inicio_construccion": "2027-04-01",
                   "inicio_operacion": "2027-06-01", "abandono_estimado": "2057-06-01"},
    }
    d.update(cambios)
    return Expediente.model_validate(d)


FIRMAS = {r: {"nombre": "Persona Ficticia", "firmado": True}
          for r in ("elabora", "suscribe", "representante_legal", "responsable_tecnico")}
SIM = {"escenarios": [{"tipo": "peor_caso"}, {"tipo": "mas_probable", "porcentaje": 20},
                      {"tipo": "alterno", "porcentaje": 20}, {"tipo": "alterno", "porcentaje": 100}],
       "umbral_radiacion_kw_m2": [5.0, 1.4], "umbral_sobrepresion_psi": [1.0, 0.5],
       "toxico_umbrales": ["IDLH", "TLV8h"], "viento_ms": 1.5, "estabilidad": "F", "tnt_porcentaje": 10}


LFD_MIN = {"lfd_anp": False, "lfd_custf": False, "lfd_sustancia_altamente_riesgosa": False}


def hacer_tr(**kw) -> Tramite:
    base = {"homoclave": "ASEA-00-015-A", "modalidad": "particular", "con_aar": False, "fecha_ingreso": ING, **LFD_MIN,
            "pago": {"comprobante": "pago-ficticio", "ejercicio": 2027, "nivel": 1, "monto": 1.0,
                     "modalidad": "particular", "fuente_cuota": "Anexo 19 RMF 2027 (ficticio)"},
            "firmas": FIRMAS,
            "entregables": {"impreso_ambos_lados": True, "memorias_usb": 4, "version_publica_testada": True,
                            "resumen_cuartillas": 15, "shp_kml_lambert_wgs84": True},
            "simulacion": SIM, "arsh": {"fecha": "2024-01-01", "equipo_multidisciplinario": ["A", "B"]}}
    base.update(kw)
    return Tramite.model_validate(base)


def evaluar(rid, inst="MIA", exp=None, tr=None, doc=DOC, tmp=None, hoy="2027-02-02"):
    carpeta = tmp
    (carpeta / "memoria.md").write_text(doc, encoding="utf-8")
    rep = compuerta(exp or hacer_exp(), carpeta, inst, tr or hacer_tr(), date.fromisoformat(hoy))
    return next(r for r in rep.resultados if r.id == rid)


def hc(h, **kw):
    return hacer_tr(homoclave=h, **kw)


# (regla, instrumento, tramite PASA, tramite FALLA)
CASOS_TRAMITE = [
    ("R01", "MIA", {}, {"modalidad": "regional"}),
    ("R02", "SASISOPA", {"homoclave": "ASEA-01-005"}, {"homoclave": "ASEA-00-030"}),
    ("R03", "MIA", {}, {"plazo_resolucion_declarado_dias": 60, "plazo_resolucion_declarado_tipo": "habiles"}),
    ("R04", "SASISOPA", {"homoclave": "ASEA-00-021", "regimen_sasisopa": "industrial_registro",
                         "fecha_notificacion_prevencion": "2027-02-05", "fecha_subsanacion": "2027-02-12"},
     {"homoclave": "ASEA-00-021", "regimen_sasisopa": "industrial_registro",
      "fecha_notificacion_prevencion": "2027-02-05", "fecha_subsanacion": "2027-03-01"}),
    ("R05", "SASISOPA", {"homoclave": "ASEA-00-022", "fecha_observaciones": "2027-03-01",
                         "fecha_respuesta_observaciones": "2027-03-10"},
     {"homoclave": "ASEA-00-022", "fecha_observaciones": "2027-03-01", "fecha_respuesta_observaciones": "2027-06-01"}),
    ("R06", "SASISOPA", {"homoclave": "ASEA-01-005", "fecha_notificacion_prevencion": "2027-02-05",
                         "fecha_subsanacion": "2027-02-10"},
     {"homoclave": "ASEA-01-005", "fecha_notificacion_prevencion": "2027-02-05", "fecha_subsanacion": "2027-03-15"}),
    ("R07", "MIA", {"fecha_notificacion_prevencion": "2027-02-10", "plazo_subsanar_otorgado_dias": 5,
                    "fecha_subsanacion": "2027-02-15"},
     {"fecha_notificacion_prevencion": "2027-02-10", "plazo_subsanar_otorgado_dias": 3}),
    ("R08", "MIA", {"fecha_integracion": "2027-02-05"}, {"fecha_integracion": "2027-02-05",
                                                         "num_solicitudes_info_adicional": 2}),
    ("R09", "MIA", {"num_prorrogas": 1, "dias_prorroga": 30, "fecha_integracion": "2027-02-05",
                    "fecha_notificacion_prorroga": "2027-03-01"},
     {"num_prorrogas": 1, "dias_prorroga": 90, "fecha_integracion": "2027-02-05",
      "fecha_notificacion_prorroga": "2027-03-01"}),
    ("R10", "MIA", {"causal_negativa": "LGEEPA 35 III a"}, {"causal_negativa": "LGEEPA 35 IV"}),
    ("R11", "MIA", {"efecto_silencio_declarado": "negativa"}, {"efecto_silencio_declarado": "positiva"}),
    ("R12", "ARSH", {"homoclave": "ASEA-00-032"}, {"homoclave": "ASEA-00-032",
                                                   "simulacion": {**SIM, "umbral_radiacion_kw_m2": [4.0, 1.4]}}),
    ("R13", "SASISOPA", {"homoclave": "ASEA-00-022"}, {"homoclave": "ASEA-00-022", "arsh": {"fecha": "2020-01-01",
                                                      "equipo_multidisciplinario": ["A", "B"]}}),
    ("R15", "MIA", {"homoclave": "ASEA-00-027", "formato": "FF-ASEA-061"}, {"homoclave": "ASEA-00-027"}),
    ("R16", "MIA", {}, {"pago": {"comprobante": "p", "ejercicio": 2026, "nivel": 1, "monto": 1.0,
                                 "modalidad": "particular", "fuente_cuota": "x"}}),
    ("R17", "MIA", {}, {"entregables": {"memorias_usb": 2}}),
    ("T06", "MIA", {}, {"pago": {}}),
    ("T07", "MIA", {}, {"firmas": {"elabora": {"nombre": "Persona Ficticia", "firmado": True}}}),
    ("T08", "MIA", {}, None),
]


@pytest.mark.parametrize("rid,inst,ok,mal", CASOS_TRAMITE, ids=[c[0] for c in CASOS_TRAMITE])
def test_regla_tramite(rid, inst, ok, mal, tmp_path):
    ok_t, hoy = hacer_tr(**ok), "2027-02-02"
    r = evaluar(rid, inst, tr=ok_t, tmp=tmp_path, hoy=hoy)
    assert r.estado == "PASA", r.evidencia
    if mal is not None:
        # R05 y R08 dependen de la fecha de hoy para el vencimiento
        r = evaluar(rid, inst, tr=hacer_tr(**mal), tmp=tmp_path, hoy="2027-09-01")
        assert r.estado == "FALLA", r.evidencia


def test_r04_r05_r06_no_aplican_a_otro_regimen(tmp_path):
    assert evaluar("R04", "SASISOPA", tr=hc("ASEA-01-005"), tmp=tmp_path).estado == "NO_APLICA"


def test_r07_prevencion_vencida_sin_subsanar(tmp_path):
    tr = hacer_tr(fecha_notificacion_prevencion="2027-02-10")
    assert evaluar("R07", tr=tr, tmp=tmp_path, hoy="2027-02-12").estado == "PASA"
    assert evaluar("R07", tr=tr, tmp=tmp_path, hoy="2027-03-30").estado == "FALLA"


def test_r07_prevencion_extemporanea_no_desecha(tmp_path):
    tr = hacer_tr(fecha_notificacion_prevencion="2027-04-01")
    r = evaluar("R07", tr=tr, tmp=tmp_path, hoy="2027-09-01")
    assert r.estado == "PASA" and "extemporánea" in r.evidencia


def test_r08_caducidad_info_adicional(tmp_path):
    tr = hacer_tr(fecha_integracion="2027-02-05", fecha_solicitud_info_adicional="2027-03-01")
    assert evaluar("R08", tr=tr, tmp=tmp_path, hoy="2027-03-10").estado == "PASA"
    assert evaluar("R08", tr=tr, tmp=tmp_path, hoy="2027-09-01").estado == "FALLA"


def test_sin_datos_no_hay_pass_falso(tmp_path):
    for rid in ("R07", "R08", "R09", "R10", "R11", "R15"):
        assert evaluar(rid, tr=hacer_tr(), tmp=tmp_path).estado == "NO_APLICA", rid


@pytest.mark.parametrize("doc,esperado", [
    (DOC, "PASA"),
    (DOC + "Conforme a la Ley de Hidrocarburos vigente.\n", "FALLA"),
    (DOC + "Conforme a la NOM-007-SECRE-2010.\n", "FALLA"),
])
def test_r14(doc, esperado, tmp_path):
    assert evaluar("R14", doc=doc, tmp=tmp_path).estado == esperado


def test_r14_nom005_tras_vigor_nom023(tmp_path):
    tr = hacer_tr(fecha_ingreso="2027-06-01")
    assert evaluar("R14", doc=DOC + "NOM-005-ASEA-2016\n", tr=tr, tmp=tmp_path).estado == "FALLA"
    assert evaluar("R14", doc=DOC + "NOM-005-ASEA-2016\n", tmp=tmp_path).estado == "PASA"


def test_r15_aviso_pozo_y_tramite_eliminado(tmp_path):
    assert evaluar("R15", tr=hacer_tr(aviso_pozo=True), tmp=tmp_path).estado == "FALLA"
    assert evaluar("R15", tr=hacer_tr(aviso_pozo=True, numero_autorizacion_arsh_aviso="ARSH-F"),
                   tmp=tmp_path).estado == "PASA"
    assert evaluar("R15", tr=hc("ASEA-00-029"), tmp=tmp_path).estado == "FALLA"


# ------------------------------------------------------------------ transversales con documentos
@pytest.mark.parametrize("rid,doc_mal", [
    ("T01", DOC + "Proyecto: Estación de Otro Nombre\n"),
    ("T01", DOC.replace(NOMBRE, NOMBRE.upper()) + f"{NOMBRE.lower()}\n"),
    ("T01", DOC + "Promovente: Otra Empresa Ficticia, S.A.\n"),
    ("T01", DOC + "RFC: ABC010101XY9\n"),
    ("T02", DOC.replace("580000.00", "580100.00")),
    ("T03", DOC.replace("1,450.00 m2", "1,900.00 m2")),
    ("T04", DOC.replace("60,000 kg", "90,000 kg")),
    ("T05", DOC + "Dato POR CONFIRMAR\n"),
    ("T05", DOC + "Razón social {{ promovente }}\n"),
    ("T05", DOC + "RFC XXXX\n"),
    ("T05", DOC + "[PENDIENTE]\n"),
    ("T05", DOC + "Cliente Ajeno Falso, S.A.\n"),
])
def test_transversal_documentos(rid, doc_mal, tmp_path):
    tr = hacer_tr(nombres_ajenos=["Cliente Ajeno Falso"])
    assert evaluar(rid, doc=DOC, tr=tr, tmp=tmp_path).estado == "PASA"
    assert evaluar(rid, doc=doc_mal, tr=tr, tmp=tmp_path).estado == "FALLA"


def test_t05_lee_docx_y_xlsx(tmp_path):
    import docx
    import openpyxl
    d = docx.Document()
    d.add_paragraph("PROYECTO FICTICIO")
    d.add_table(rows=1, cols=1).cell(0, 0).text = "Pendiente POR CONFIRMAR"
    d.save(tmp_path / "a.docx")
    wb = openpyxl.Workbook()
    wb.active["A1"] = "{{ variable }}"
    wb.save(tmp_path / "b.xlsx")
    rep = compuerta(hacer_exp(), tmp_path, "MIA", hacer_tr())
    t05 = next(r for r in rep.resultados if r.id == "T05")
    assert t05.estado == "FALLA" and "a.docx" in t05.evidencia and "b.xlsx" in t05.evidencia


def test_t02_incoherencia_interna_del_expediente(tmp_path):
    exp = hacer_exp()
    exp.ubicacion.superficie_predio = {"valor": 5000, "unidad": "m2"}
    assert evaluar("T02", exp=exp, tmp=tmp_path).estado == "FALLA"


def test_t09_t10_t11_expediente(tmp_path):
    assert evaluar("T09", tmp=tmp_path).estado == "PASA"
    exp = hacer_exp()
    exp.proyecto.rfc = None
    assert evaluar("T09", exp=exp, tmp=tmp_path).estado == "FALLA"
    assert evaluar("T10", tmp=tmp_path).estado == "PASA"
    exp = hacer_exp()
    exp.conflictos.append({"id": "C1", "campo": "proyecto.nombre", "opciones": []})
    assert evaluar("T10", exp=exp, tmp=tmp_path).estado == "FALLA"
    assert evaluar("T11", tmp=tmp_path).estado == "PASA"
    exp = hacer_exp()
    exp.procedencia["proyecto.nombre"] = {}
    assert evaluar("T11", exp=exp, tmp=tmp_path).estado == "FALLA"


# ------------------------------------------------------------------ bloqueadas, calendario, compuerta, CLI
def test_bloqueadas_son_advertencia_nunca_pasa(tmp_path):
    (tmp_path / "m.md").write_text(DOC, encoding="utf-8")
    bloq = [r for r in REGISTRO if r.bloqueada]
    assert len(bloq) == 7 and len(REGISTRO) - len(bloq) == 49
    for inst in ("MIA", "ARSH", "SASISOPA"):
        rep = compuerta(hacer_exp(), tmp_path, inst, hacer_tr())
        for r in rep.resultados:
            if r.bloqueada:
                assert r.estado in ("ADVERTENCIA", "NO_APLICA") and "BLOQUEADA" in r.evidencia or r.estado == "NO_APLICA"
    assert next(r for r in compuerta(hacer_exp(), tmp_path, "MIA", hacer_tr()).resultados if r.id == "B01").estado == "ADVERTENCIA"


def test_calendario():
    assert primer_tercio(82) == 28
    # viernes 2027-02-05 + 1 día hábil = lunes; con lunes inhábil, martes
    assert sumar_dias(date(2027, 2, 5), 1, "habiles") == date(2027, 2, 8)
    assert sumar_dias(date(2027, 2, 5), 1, "habiles", {date(2027, 2, 8)}) == date(2027, 2, 9)
    assert sumar_dias(date(2027, 2, 1), 82, "naturales") == date(2027, 4, 24)


def mia_completa(carpeta):
    """Entregables MIA generados, sin HITL pendiente y con versión pública (reglas M01-M06)."""
    from omega.mia import generar_mia
    from test_validador_instrumentos import completar_mia
    r = generar_mia(hacer_exp(), carpeta)
    completar_mia(r)
    (carpeta / "MIA_version_publica.docx").write_bytes(r["docx"].read_bytes())


def test_compuerta_exporta_cuando_todo_esta_bien(tmp_path):
    (tmp_path / "memoria.md").write_text(DOC, encoding="utf-8")
    mia_completa(tmp_path)
    rep = compuerta(hacer_exp(), tmp_path, "MIA", hacer_tr(), date(2027, 2, 2))
    assert rep.resultado == "EXPORTAR", rep.motivos
    assert rep.calendario and "EXPORTAR" in rep.a_markdown() and '"resultado": "EXPORTAR"' in rep.a_json()


def test_compuerta_no_exporta(tmp_path):
    rep = compuerta(hacer_exp(), tmp_path, "MIA", hacer_tr())
    assert rep.resultado == "NO_EXPORTAR" and any("no hay documentos" in m for m in rep.motivos)
    (tmp_path / "memoria.md").write_text(DOC + "POR CONFIRMAR\n", encoding="utf-8")
    rep = compuerta(hacer_exp(), tmp_path, "MIA", hacer_tr())
    assert rep.resultado == "NO_EXPORTAR" and any("POR CONFIRMAR" in m for m in rep.motivos)
    (tmp_path / "memoria.md").write_text(DOC, encoding="utf-8")
    rep = compuerta(hacer_exp(), tmp_path, "MIA", hacer_tr(pago={}))  # P1 en FALLA
    assert rep.resultado == "NO_EXPORTAR"


def test_compuerta_instrumento_invalido(tmp_path):
    with pytest.raises(ValueError):
        compuerta(hacer_exp(), tmp_path, "XYZ")


def test_cli_validar(tmp_path, capsys):
    from omega.expediente.io import guardar
    carpeta = tmp_path / "salida"
    carpeta.mkdir()
    (carpeta / "memoria.md").write_text(DOC, encoding="utf-8")
    mia_completa(carpeta)
    (carpeta / "tramite.json").write_text(hacer_tr().model_dump_json(), encoding="utf-8")
    guardar(hacer_exp(), carpeta / "expediente.json")
    rc = main(["validar", "--instrumento", "MIA", "--carpeta", str(carpeta), "--salida", str(tmp_path / "rep")])
    assert rc == 0 and (tmp_path / "rep" / "reporte_cero_rechazos.md").exists()
    assert "EXPORTAR" in capsys.readouterr().out
    (carpeta / "memoria.md").write_text(DOC + "{{ x }}\n", encoding="utf-8")
    assert main(["validar", "--instrumento", "MIA", "--carpeta", str(carpeta), "--json"]) == 1
    assert main(["validar", "--instrumento", "MIA", "--carpeta", str(tmp_path / "no")]) == 2


def test_dias_habiles_saltan_inhabiles():
    # 2026-04-01 (mié) + 1 día hábil: jue 2 y vie 3 son inhábiles (Semana Santa), sáb/dom → lun 6
    assert sumar_dias(date(2026, 4, 1), 1, "habiles", dias_inhabiles_por_defecto()) == date(2026, 4, 6)
    assert sumar_dias(date(2026, 4, 1), 1, "habiles", set()) == date(2026, 4, 2)


def test_calendario_avisa_anio_sin_datos_y_por_confirmar():
    assert any("sin datos" in a and "2028" in a for a in avisos_calendario(date(2028, 1, 3), date(2028, 2, 1)))
    assert any("POR CONFIRMAR" in a and "2026-04-02" in a for a in avisos_calendario(date(2026, 4, 1), date(2026, 4, 10)))
    assert not any("sin datos" in a for a in avisos_calendario(date(2026, 5, 6), date(2026, 5, 8)))


@pytest.mark.parametrize("crit,nivel", [((False, False, False), 1), ((True, False, False), 2),
                                        ((True, True, False), 2), ((True, True, True), 3)])
def test_nivel_lfd_tablas_a_b(crit, nivel):
    assert nivel_lfd(*crit) == nivel


def test_nivel_lfd_faltante_no_se_asume():
    assert nivel_lfd(True, None, False) is None


def test_r16_nivel_declarado_distinto_falla(tmp_path):
    pago = {"comprobante": "p", "ejercicio": 2027, "nivel": 1, "monto": 1.0, "modalidad": "particular", "fuente_cuota": "x"}
    crit = {"lfd_anp": True, "lfd_custf": False, "lfd_sustancia_altamente_riesgosa": True}  # 3+1+3=7 → 2
    r = evaluar("R16", tr=hacer_tr(pago=pago, **crit), tmp=tmp_path)
    assert r.estado == "FALLA" and "calculado 2" in r.evidencia
    r = evaluar("R16", tr=hacer_tr(pago={**pago, "nivel": 2}, **crit), tmp=tmp_path)
    assert r.estado == "PASA"
    r = evaluar("R16", tr=hacer_tr(pago={**pago, "nivel": 2}, lfd_custf=None), tmp=tmp_path)
    assert r.estado == "FALLA" and "faltan criterios" in r.evidencia


def test_plazo_del_promovente_no_se_alarga_con_inhabil_dudoso():
    """Un inhábil POR CONFIRMAR (2-abr-2026) alarga el plazo de la autoridad, pero no el del promovente."""
    from omega.validador.calendario import calcular_calendario, dias_inhabiles_por_defecto
    from datetime import date
    tr = hacer_tr(fecha_ingreso=date(2026, 3, 30), fecha_notificacion_prevencion=date(2026, 3, 30))
    hitos = {h.nombre: h.limite for h in calcular_calendario("MIA", tr, dias_inhabiles_por_defecto())}
    assert date(2026, 4, 2) in dias_inhabiles_por_defecto()
    subsanar = hitos["Fecha límite para subsanar la prevención"]
    assert subsanar == date(2026, 4, 6)  # 31-mar, 1, 2, 3, 6-abr: los días dudosos cuentan como hábiles
