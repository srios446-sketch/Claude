"""H5 · SASISOPA. Expediente sintético de PROYECTO FICTICIO."""
import json
import shutil
import zipfile
from datetime import date, timedelta

import pytest
from docx import Document
from openpyxl import load_workbook

import sinteticos as S
from omega.cli import main
from omega.expediente.io import guardar
from omega.expediente.modelo import Expediente
from omega.expediente.unidades import Cantidad
from omega.sasisopa import DatosFaltantes, cargar_catalogo, generar_paquete
from omega.sasisopa.generador import PROHIBIDOS, _texto_docx, cargar_anexos


def _exp(tipo="estacion_servicio") -> Expediente:
    return Expediente.model_validate({
        "proyecto": {"nombre": S.NOMBRE, "promovente": S.PROMOVENTE, "rfc": S.RFC,
                     "domicilio": "Calle Ficticia 1, Colonia Prueba", "correo": "contacto@ficticio.invalid",
                     "representante_legal": {"nombre": S.REPRESENTANTE, "poder_notarial": "Escritura ficticia 0",
                                             "cargo": "Apoderado legal"},
                     "responsable_tecnico": {"nombre": S.RESPONSABLE, "cedula": S.CEDULA},
                     "tipo_instalacion": tipo, "etapa": "operacion"},
        "ubicacion": {"direccion": "Calle Ficticia 1", "municipio": "Municipio Ficticio", "estado": "Estado Ficticio"},
        "sustancias": [{"nombre": "Gasolina", "cas": "86290-81-5", "inventario_maximo": Cantidad(valor=60000, unidad="L").model_dump(),
                        "estado_fisico": "liquido", "hds": "hds_gasolina_FICTICIA.pdf"}],
        "equipos": [{"tag": "TQ-01", "tipo": "Tanque subterráneo", "capacidad": Cantidad(valor=60000, unidad="L").model_dump(),
                     "sustancia": "Gasolina"}],
        "permisos": [{"numero": S.PERMISO, "autoridad": "CNE", "actividad": "Expendio",
                      "vigencia": date(2036, 1, 1)}],
        "fechas": {"fecha_arsh": date.today() - timedelta(days=365)},
        "receptores": [{"nombre": "Escuela ficticia", "tipo": "escuela", "distancia_m": 120}],
    })


@pytest.fixture(scope="module")
def paquete(tmp_path_factory):  # estación de servicio = expendio al público: comercial
    return generar_paquete(_exp(), tmp_path_factory.mktemp("sas"), "comercial")


@pytest.fixture(scope="module")
def paquete_ind(tmp_path_factory):
    return generar_paquete(_exp("ducto"), tmp_path_factory.mktemp("sasind"), "industrial")


def test_genera_todos_los_documentos(paquete):
    cat = cargar_catalogo()
    esperados = sum(len(e["documentos"]) for e in cat["elementos"]) + 2  # + manual + Programa de Implementación
    assert len(paquete["documentos"]) == esperados
    assert all(p.exists() for p in paquete["documentos"])
    assert len(cat["elementos"]) == 18
    assert len(zipfile.ZipFile(paquete["zip"]).namelist()) == esperados + 1


def test_sin_marcadores_ni_otro_cliente(paquete):
    for p in paquete["documentos"]:
        t = _texto_docx(p)
        for m in PROHIBIDOS + ("None", "[F1", "[F2", "omega-asea"):
            assert m not in t, (p.name, m)
        assert S.PROMOVENTE in t and S.RESPONSABLE in t
    manual = next(p for p in paquete["documentos"] if p.name.startswith("M-00"))
    t = _texto_docx(manual)
    assert "Gasolina" in t and "TQ-01" in t and S.PERMISO in t


def test_matriz_cubre_18_elementos(paquete):
    ws = load_workbook(paquete["matriz"])["Matriz"]
    filas = list(ws.iter_rows(min_row=2, values_only=True))
    assert {f[0] for f in filas if isinstance(f[0], int)} == set(range(1, 19))
    assert all(f[7] and f[6] for f in filas)


def test_falla_si_falta_dato(tmp_path):
    e = _exp()
    e.proyecto.responsable_tecnico.cedula = None
    with pytest.raises(DatosFaltantes):
        generar_paquete(e, tmp_path, "comercial")
    assert not list(tmp_path.glob("*.docx"))
    with pytest.raises(ValueError):
        generar_paquete(_exp(), tmp_path, "otro")


def test_cli(tmp_path):
    guardar(_exp(), tmp_path / "expediente.json")
    assert main(["--expediente", str(tmp_path / "expediente.json"), "sasisopa", "generar",
                 "--regimen", "comercial", "--salida", str(tmp_path / "out")]) == 0
    ws = load_workbook(tmp_path / "out" / "Matriz_cumplimiento_SASISOPA.xlsx")["Matriz"]
    assert any("Anexo II" in str(f[7]) for f in ws.iter_rows(min_row=2, values_only=True))


def test_arsh_vencido_o_ausente_y_comercial_con_fundamento(tmp_path):
    for fa in (date.today() - timedelta(days=2000), None):
        e = _exp()
        e.fechas.fecha_arsh = fa
        with pytest.raises(DatosFaltantes, match="fecha_arsh"):
            generar_paquete(e, tmp_path, "comercial")


def test_documento_puente_por_numeral_en_ambos_regimenes(paquete, paquete_ind):
    anexos = cargar_anexos()
    for pq, reg in ((paquete, "comercial"), (paquete_ind, "industrial")):
        ws = load_workbook(pq["matriz"])["Documento puente"]
        filas = list(ws.iter_rows(min_row=2, values_only=True))
        assert ws["G1"].value.startswith("Tomo/Sección/Página")
        assert len(filas) == sum(len(a["numerales"]) for a in anexos["anexo_ii"][reg])
        assert {f[0].split(".")[0] for f in filas} == {str(n) for n in range(1, 19)} and all(f[4] and f[6] for f in filas)
    cat = cargar_catalogo()  # cada elemento apunta al apartado del Anexo que su fundamento cita
    for el in cat["elementos"]:
        for reg in ("industrial", "comercial"):
            assert f"ap. {anexos['elemento_apartado'][str(el['numero'])]} " in el["fundamento"][reg], (el["numero"], reg)


def test_programa_de_implementacion(paquete, paquete_ind):
    for pq, plazo in ((paquete, "Plazo de ejecución"), (paquete_ind, "dos años")):
        pi = next(p for p in pq["documentos"] if p.name.startswith("PI-00"))
        t = _texto_docx(pi)
        assert plazo in t and S.RESPONSABLE in t and "Pendiente HITL 4" in t and "Anexo" in t


def test_regimen_contra_tipo_de_instalacion(tmp_path):
    for tipo, reg in (("estacion_servicio", "industrial"), ("ducto", "comercial"), ("almacenamiento", "comercial"),
                      ("gas_lp", "comercial"), ("otro", "industrial")):
        with pytest.raises(DatosFaltantes, match="régimen|confirma"):
            generar_paquete(_exp(tipo), tmp_path, reg)
    assert not list(tmp_path.glob("*.docx"))


def test_compuerta_sasisopa(paquete, paquete_ind, tmp_path):
    from omega.validador import compuerta
    from omega.validador.tramite import Tramite
    for pq, reg in ((paquete, "comercial"), (paquete_ind, "industrial_registro")):
        c = tmp_path / reg
        shutil.copytree(pq["zip"].parent, c)
        r = compuerta(_exp(), c, "SASISOPA", Tramite(regimen_sasisopa=reg))
        est = {x.id: x.estado for x in r.resultados}
        assert r.resultado == "NO_EXPORTAR" and est["T05"] == "FALLA"  # HITL 4 sin redactar
        assert est["S01"] == "FALLA" and est["S04"] == "FALLA"         # puente "p. Pendiente", sin desarrollo técnico
        assert est["S03"] == "FALLA"                                   # sin dictamen del Tercero
        assert est["S02"] == ("FALLA" if reg == "comercial" else "NO_APLICA")  # PI sin firma ni fechas
        for f in c.glob("PI-00_*.docx"):
            f.unlink()
        est = {x.id: x.estado for x in compuerta(_exp(), c, "SASISOPA", Tramite(regimen_sasisopa=reg)).resultados}
        assert est["S02"] == ("FALLA" if reg == "comercial" else "NO_APLICA")


def _estados(c, reg="comercial"):
    from omega.validador import compuerta
    from omega.validador.tramite import Tramite
    return {x.id: x.estado for x in compuerta(_exp(), c, "SASISOPA", Tramite(regimen_sasisopa=reg)).resultados}


def _redactar(c, texto):
    for f in [*c.glob("E*.docx"), *c.glob("M-00*.docx")]:
        d = Document(str(f))
        for p in d.paragraphs:
            if "Sección a revisar por el responsable" in p.text:
                p.text = texto
        d.save(str(f))


def test_compuerta_sasisopa_relleno_puente_y_zip(paquete, tmp_path):
    for i, relleno in enumerate(("", "TBD", "N/A", "Lorem ipsum")):
        c = tmp_path / f"r{i}"
        shutil.copytree(paquete["zip"].parent, c)
        _redactar(c, relleno)
        e = _estados(c)
        assert e["S04"] == "FALLA" and (e["T12"] == "FALLA" if not relleno else e["T05"] == "FALLA"), relleno
    c = tmp_path / "p"
    shutil.copytree(paquete["zip"].parent, c)
    _redactar(c, " ".join(f"palabra{i}" for i in range(45)))
    assert _estados(c)["S04"] == "PASA"
    # puente: "p. N/A" o archivo inexistente no pasan; "p. 3" con archivo real sí
    wb = load_workbook(c / "Matriz_cumplimiento_SASISOPA.xlsx")
    ws = wb["Documento puente"]
    for fila in ws.iter_rows(min_row=2):
        fila[-1].value = "E01-1 / sección «4. Desarrollo técnico» / p. N/A"
    wb.save(c / "Matriz_cumplimiento_SASISOPA.xlsx")
    assert _estados(c)["S01"] == "FALLA"
    for fila in ws.iter_rows(min_row=2):
        fila[-1].value = "E01-1 / sección «4. Desarrollo técnico» / p. 1"
    wb.save(c / "Matriz_cumplimiento_SASISOPA.xlsx")
    assert _estados(c)["S01"] == "PASA"
    for fila in ws.iter_rows(min_row=2):  # S01: la página 99 no existe en un documento de pocas páginas
        fila[-1].value = "E01-1 / sección «4. Desarrollo técnico» / p. 99"
    wb.save(c / "Matriz_cumplimiento_SASISOPA.xlsx")
    assert _estados(c)["S01"] == "FALLA"
    for fila in ws.iter_rows(min_row=2):
        fila[-1].value = "E01-1 / sección «4. Desarrollo técnico» / p. 1"
    wb.save(c / "Matriz_cumplimiento_SASISOPA.xlsx")
    ws["F2"] = "no_existe.docx"
    wb.save(c / "Matriz_cumplimiento_SASISOPA.xlsx")
    assert _estados(c)["S01"] == "FALLA"
    # el .zip se revisa: conserva los .docx esqueleto con HITL 4
    z = tmp_path / "z"
    z.mkdir()
    shutil.copy(paquete["zip"], z)
    from omega.validador import compuerta
    from omega.validador.tramite import Tramite
    rep = compuerta(_exp(), z, "SASISOPA", Tramite(regimen_sasisopa="comercial"))
    assert rep.resultado == "NO_EXPORTAR" and any(".zip/" in d for d in rep.documentos)
    assert any(h.startswith("T05") for h in rep.motivos)


def test_reempaquetar_toma_documentos_completados(tmp_path):
    from omega.sasisopa.generador import reempaquetar
    r = generar_paquete(_exp(), tmp_path, "comercial")
    doc = r["documentos"][0]
    d = Document(doc); d.add_paragraph("TEXTO COMPLETADO A MANO"); d.save(doc)
    assert reempaquetar(tmp_path) == [r["zip"]]
    with zipfile.ZipFile(r["zip"]) as z:
        z.extract(doc.name, tmp_path / "x")
    assert "TEXTO COMPLETADO A MANO" in _texto_docx(tmp_path / "x" / doc.name)
    doc.unlink()
    with pytest.raises(FileNotFoundError):
        reempaquetar(tmp_path)


def _llenar_pi(c, inicio, fin, firma="Firmado"):
    for f in c.glob("PI-00_*.docx"):
        d = Document(str(f))
        for t in d.tables:
            h = [x.text for x in t.rows[0].cells]
            for r in t.rows[1:]:
                if "Fecha de inicio" in h:
                    r.cells[3].text, r.cells[4].text = inicio, fin
                if h[:3] == ["Función", "Nombre", "Firma"]:
                    r.cells[2].text = firma
        d.save(str(f))


def test_s02_firma_y_plazo(paquete_ind, tmp_path):
    from omega.validador import compuerta
    from omega.validador.tramite import Tramite

    def s02(c):
        return {x.id: x.estado for x in compuerta(_exp("ducto"), c, "SASISOPA", Tramite(regimen_sasisopa="industrial_autorizacion")).resultados}["S02"]
    for i, (ini, fin, firma, esp) in enumerate((("01/03/2027", "01/03/2029", "Firmado", "PASA"),
                                                ("01/03/2027", "02/03/2029", "Firmado", "FALLA"),   # 2 años y 1 día
                                                ("01/03/2027", "01/03/2028", "", "FALLA"),            # sin firma
                                                ("Pendiente HITL 4", "Pendiente HITL 4", "Firmado", "FALLA"))):  # sin fechas
        c = tmp_path / f"s{i}"
        shutil.copytree(paquete_ind["zip"].parent, c)
        _llenar_pi(c, ini, fin, firma)
        assert s02(c) == esp, (ini, fin, firma)


def test_organigrama_del_expediente(tmp_path):
    e = _exp()
    e.organigrama = [{"puesto": "Gerente de operaciones", "nombre": "Persona Ficticia Gerente", "reporta_a": "Representante legal"}]
    r = generar_paquete(e, tmp_path, "comercial")
    assert any("Gerente de operaciones" in _texto_docx(d) and "Persona Ficticia Gerente" in _texto_docx(d) for d in r["documentos"])
