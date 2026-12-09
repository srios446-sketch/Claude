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
        assert est["S01"] == "PASA" and est["S03"] == "FALLA"          # sin dictamen del Tercero
        assert est["S02"] == ("PASA" if reg == "comercial" else "NO_APLICA")
        for f in c.glob("PI-00_*.docx"):
            f.unlink()
        est = {x.id: x.estado for x in compuerta(_exp(), c, "SASISOPA", Tramite(regimen_sasisopa=reg)).resultados}
        assert est["S02"] == ("FALLA" if reg == "comercial" else "NO_APLICA")
