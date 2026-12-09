import csv
import json
import math
from pathlib import Path

import pytest
from openpyxl import Workbook

from omega.cli import main
from omega.consecuencias import escenarios as E, resultados as R, verificador as V
from omega.expediente.io import cargar, guardar
from omega.expediente.modelo import Equipo, Expediente, Sustancia
from omega.expediente.unidades import Cantidad

CASOS = json.loads((Path(__file__).resolve().parents[2] / "omega-asea/06_consecuencias/casos_prueba.json").read_text())
CASO = {c["id"]: c for c in CASOS["casos"]}


def aprox(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ---- casos de casos_prueba.json
def test_c1_epa_gas():
    c = CASO["C1"]; e = c["entradas"]
    assert aprox(V.descarga_gas_epa(e["HA_in2"], e["Pt_psia"], e["Tt_K"], e["GF"]), c["salida_esperada"]["QR_lb_min"], c["tolerancia"])


@pytest.mark.parametrize("cid,key", [("C2", "distancia_m"), ("C3", None)])
def test_c2_c3_vce_tnt(cid, key):
    c = CASO[cid]; e = c["entradas"]
    kg = e.get("W_kg") or e["W_lb"] * 0.45359237
    d = V.distancia_tnt_1psi(kg, 46333.0)
    esperado = c["salida_esperada"]["distancia_m"] if key else c["salida_esperada"]["distancia_mi"] * 1609.344
    assert aprox(d, esperado, c["tolerancia"])


def test_c4_flujo_estrangulado():
    c = CASO["C4"]
    r = V.presion_critica_ratio(1.4)
    assert aprox(r, c["salida_esperada"]["r_crit"], c["tolerancia"])
    assert aprox(1 / r, c["salida_esperada"]["P0_min_atm"], 0.01)


def test_c5_pasquill():
    for x in CASO["C5"]["entradas_salidas"]:
        got = V.estabilidad_pasquill(x["U10_m_s"], x["periodo"], x.get("radiacion"), x.get("nubes"))
        assert got == x["esperado"], x


def test_c6_umbrales():
    t = CASO["C6"]["salida_esperada"]
    assert V.UMBRALES_ASEA["rad_alto_kw_m2"] == t["alto_riesgo"]["radiacion_kW_m2"]
    assert V.UMBRALES_ASEA["rad_amort_kw_m2"] == t["amortiguamiento"]["radiacion_kW_m2"]
    assert V.UMBRALES_ASEA["sob_alto_psi"] == t["alto_riesgo"]["sobrepresion_psi"]
    assert V.UMBRALES_ASEA["sob_amort_psi"] == t["amortiguamiento"]["sobrepresion_psi"]
    assert V.ETA_TNT == t["eficiencia_TNT"]
    assert E.METEO["viento_m_s"] == t["meteorologia_default"]["viento_m_s"]
    assert (E.METEO["estabilidad_dia"], E.METEO["estabilidad_noche"]) == ("A-B", "F")


def test_c8_c9_c10_regresion():
    c = CASO["C8"]["entradas"]
    d = c["d_orificio_m"]
    assert aprox(V.descarga_gas(c["P0_Pa_abs"], c["T0_K"], d, c["gamma"], c["M_kg_mol"], 1.0), 0.877, 0.01)
    assert aprox(V.descarga_gas(c["P0_Pa_abs"], c["T0_K"], d, c["gamma"], c["M_kg_mol"], 0.62), 0.544, 0.01)
    for x in CASO["C9"]["entradas_salidas"]:
        D, t = V.bola_fuego_dimensiones(x["m_kg"])
        assert aprox(D, x["CCPS"]["D_m"], 0.01) and aprox(t, x["CCPS"]["t_s"], 0.01)
    assert aprox(V.peem_mudan(10), 56.1, 0.01) and aprox(V.peem_shokri_beyler(10), 48.0, 0.01)


def test_flujo_no_estrangulado_continuo():
    # justo a ambos lados de la relación crítica el caudal es continuo
    a = V.descarga_gas(190000, 300, 0.01, 1.4, 0.029)
    b = V.descarga_gas(185000, 300, 0.01, 1.4, 0.029)
    assert aprox(a, b, 0.05)


def test_liquido_y_flasheo():
    assert aprox(V.descarga_liquido(201325, 0.01, 1000.0), 0.61 * math.pi * 0.01**2 / 4 * math.sqrt(2 * 1000 * 1e5), 1e-9)
    assert V.fraccion_flasheo(2.5, 250, 231.1, 426) == pytest.approx(1 - math.exp(-2.5 * 18.9 / 426))
    assert V.fraccion_flasheo(2.5, 200, 231.1, 426) == 0


# ---- escenarios
@pytest.fixture
def exp():
    e = Expediente(
        sustancias=[Sustancia(nombre="propano", cas="74-98-6", estado_fisico="gas_licuado", densidad_kg_m3=500),
                    Sustancia(nombre="gasolina", estado_fisico="liquido", densidad_kg_m3=740)],
        equipos=[Equipo(tag="TK-1", capacidad=Cantidad(valor=5, unidad="m3"), sustancia="propano"),
                 Equipo(tag="TK-2", capacidad=Cantidad(valor=2, unidad="m3"), sustancia="propano"),
                 Equipo(tag="TG-1", capacidad=Cantidad(valor=20, unidad="m3"), sustancia="gasolina")])
    return e


def test_generar_y_roundtrip(exp, tmp_path):
    esc = E.generar_escenarios(exp, {"TK-1": 100.0}, {"TG-1": 15.0})
    ids = [s.id for s in esc]
    assert "TK-1-PC" in ids and "TK-2-PC" not in ids and "TG-1-PC" in ids   # peor caso: mayor inventario por sustancia
    assert {"TK-1-MP20", "TK-2-MP20", "TG-1-AL100"} <= set(ids)
    mp = next(s for s in esc if s.id == "TK-1-MP20")
    assert mp.diametro_orificio_mm == 20.0 and mp.inventario_kg == 2500
    assert next(s for s in esc if s.id == "TK-2-MP20").diametro_orificio_mm is None
    ruta = E.exportar_excel(esc, tmp_path / "e.xlsx")
    from openpyxl import load_workbook
    wb = load_workbook(ruta)
    assert wb.sheetnames[0] == "Resumen" and len(wb.sheetnames) == 2 + len(esc)
    enc = [c.value for c in wb["Resumen"][1]]
    assert "Clave" in enc and "Inventario fugado (kg)" in enc and not any("POR CONFIRMAR" in str(h) for h in enc)
    r = next(x for x in wb["Resumen"].iter_rows(min_row=2, values_only=True) if x[0] == "TK-1-MP20")
    assert r[enc.index("Diámetro de fuga (cm)")] == 2.0
    assert [c.value for c in wb["Auxiliar"][1]][:2] == ["Clave", "Equipo (TAG)"] and "Composición" in E.faltantes_anexo2(esc)
    assert "POR CONFIRMAR" in str([c.value for r in wb["Resumen"].iter_rows() for c in r])
    assert E.leer_escenarios(ruta) == esc


# ---- resultados
def _csv(ruta, filas, cols=R.COLUMNAS):
    with open(ruta, "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(filas)
    return ruta


@pytest.fixture
def exp_esc(exp):
    exp.escenarios = E.generar_escenarios(exp, {"TK-1": 100.0}, {"TG-1": 15.0})
    return exp


def test_validacion_columnas_y_unidades(exp_esc, tmp_path):
    with pytest.raises(R.ErrorResultados, match="Faltan"):
        R.validar(_csv(tmp_path / "a.csv", [], R.COLUMNAS[:-1]) if False else _csv(tmp_path / "a.csv", [["TK-1-PC", "m"]], R.COLUMNAS[:2]), exp_esc)
    with pytest.raises(R.ErrorResultados, match="sobran"):
        R.validar(_csv(tmp_path / "b.csv", [["TK-1-PC", "m", 1, 1, 1, 1, 1, 1, 9]], R.COLUMNAS + ["x"]), exp_esc)
    with pytest.raises(R.ErrorResultados, match="unidad_distancia"):
        R.validar(_csv(tmp_path / "c.csv", [["TK-1-PC", "yardas", 1, 1, 1, 1, 1, 1]]), exp_esc)
    with pytest.raises(R.ErrorResultados, match="no es numérico"):
        R.validar(_csv(tmp_path / "d.csv", [["TK-1-PC", "m", "abc", 1, 1, 1, 1, 1]]), exp_esc)
    with pytest.raises(R.ErrorResultados, match=">= 0"):
        R.validar(_csv(tmp_path / "e.csv", [["TK-1-PC", "m", -1, 1, 1, 1, 1, 1]]), exp_esc)
    with pytest.raises(R.ErrorResultados, match="no está en el expediente"):
        R.validar(_csv(tmp_path / "f.csv", [["NOPE", "m", 1, 1, 1, 1, 1, 1]]), exp_esc)
    with pytest.raises(R.ErrorResultados, match="sin ninguna"):
        R.validar(_csv(tmp_path / "g.csv", [["TK-1-PC", "m", "", "", "", "", "", ""]]), exp_esc)
    with pytest.raises(R.ErrorResultados, match="duplicado"):
        R.validar(_csv(tmp_path / "h.csv", [["TK-1-PC", "m", 1, "", "", "", "", ""]] * 2), exp_esc)


def test_importar_hitl3_y_unidades(exp_esc, tmp_path):
    f = _csv(tmp_path / "r.csv", [["TK-1-PC", "ft", 100, 200, 300, "", "", ""]])
    with pytest.raises(R.ErrorResultados, match="HITL 3"):
        R.importar(exp_esc, f, "Sebastian", confirmado=False)
    assert exp_esc.resultados_consecuencias == []
    with pytest.raises(R.ErrorResultados, match="persona"):
        R.importar(exp_esc, f, " ", confirmado=True)
    R.importar(exp_esc, f, "Sebastian", confirmado=True)
    r = exp_esc.resultados_consecuencias[0]
    assert r.rad_5_kw_m2_m == pytest.approx(30.48) and r.sob_0_5_psi_m is None
    assert r.procedencia == "PHAST/EFFECTS, capturado por Sebastian" and r.confirmado_hitl3


def test_importar_xlsx(exp_esc, tmp_path):
    wb = Workbook(); ws = wb.active
    ws.append(R.COLUMNAS); ws.append(["TK-1-PC", "km", 0.5, 1, "", "", "", ""])
    wb.save(tmp_path / "r.xlsx")
    R.importar(exp_esc, tmp_path / "r.xlsx", "P", confirmado=True)
    assert exp_esc.resultados_consecuencias[0].rad_5_kw_m2_m == 500


# ---- verificador
def test_verificar_ok_revisar_y_sin_modelo(exp_esc, tmp_path):
    pc = next(s for s in exp_esc.escenarios if s.id == "TK-1-PC")
    d5 = V.bola_fuego_distancia(pc.inventario_kg, 46333.0, 5.0)
    tnt = V.distancia_tnt_1psi(pc.inventario_kg, 46333.0)
    assert d5 > 50 and 100 < tnt < 1000
    f = _csv(tmp_path / "r.csv", [["TK-1-PC", "m", d5 * 1.1, V.bola_fuego_distancia(pc.inventario_kg, 46333.0, 1.4) * 1.5, tnt, 50, "", ""],
                                  ["TK-1-MP20", "m", 30, "", "", "", "", ""]])
    R.importar(exp_esc, f, "S", confirmado=True)
    res = {(c.escenario, c.metrica): c for c in V.verificar(exp_esc)}
    assert res[("TK-1-PC", "rad_5_kw_m2_m")].estado == "OK"
    assert res[("TK-1-PC", "rad_1_4_kw_m2_m")].estado == "REVISAR"
    assert res[("TK-1-PC", "sob_1_psi_m")].estado == "OK"
    assert res[("TK-1-PC", "sob_0_5_psi_m")].estado == "SIN MODELO"
    assert res[("TK-1-MP20", "rad_5_kw_m2_m")].estado == "SIN MODELO"


def test_verificar_charco_y_no_confirmados(exp_esc, tmp_path):
    d = V.incendio_charco_distancia(15, 5.0, 43700, 350, 2.1, 370)
    assert d and d > 15
    R.importar(exp_esc, _csv(tmp_path / "r.csv", [["TG-1-PC", "m", d, "", "", "", "", ""]]), "S", confirmado=True)
    assert V.verificar(exp_esc)[0].estado == "OK"
    exp_esc.resultados_consecuencias[0].confirmado_hitl3 = False
    assert V.verificar(exp_esc) == []


# ---- CLI
def test_cli_h3(exp, tmp_path, capsys):
    ruta = str(tmp_path / "expediente.json")
    guardar(exp, ruta)
    xl = str(tmp_path / "esc.xlsx")
    assert main(["--expediente", ruta, "escenarios", "exportar", "--salida", xl, "--diametro-mm", "TK-1=100", "--charco-m", "TG-1=15"]) == 0
    assert Path(xl).exists() and len(cargar(ruta).escenarios) == 8
    e = cargar(ruta); e.escenarios[0].id = "HZ-N1-1"; guardar(e, ruta)  # escenario del HAZOP
    assert main(["--expediente", ruta, "escenarios", "exportar", "--salida", xl, "--diametro-mm", "TK-1=100", "--charco-m", "TG-1=15"]) == 0
    assert "HZ-N1-1" in [x.id for x in cargar(ruta).escenarios]  # regenerar no borra el HAZOP
    e = cargar(ruta); e.escenarios = [x for x in e.escenarios if x.id != "HZ-N1-1"]; guardar(e, ruta)
    f = _csv(tmp_path / "r.csv", [["TK-1-PC", "m", 1000, "", "", "", "", ""]])
    assert main(["--expediente", ruta, "resultados", "importar", str(f), "--persona", "S"]) == 1  # sin confirmación
    assert main(["--expediente", ruta, "resultados", "importar", str(f), "--persona", "S", "--confirmo"]) == 0
    assert main(["--expediente", ruta, "verificar"]) == 1   # 1000 m vs bola de fuego -> REVISAR
    assert "REVISAR" in capsys.readouterr().out


def test_exportar_invalida_resultado_de_escenario_cambiado(exp, tmp_path):
    ruta = str(tmp_path / "expediente.json")
    guardar(exp, ruta)
    xl = str(tmp_path / "esc.xlsx")
    arg = ["--expediente", ruta, "escenarios", "exportar", "--salida", xl, "--diametro-mm", "TK-1=100", "--charco-m", "TG-1=15"]
    assert main(arg) == 0
    f = _csv(tmp_path / "r.csv", [["TK-1-PC", "m", 1000, "", "", "", "", ""]])
    assert main(["--expediente", ruta, "resultados", "importar", str(f), "--persona", "S", "--confirmo"]) == 0
    assert main(arg) == 0 and cargar(ruta).resultados_consecuencias[0].confirmado_hitl3  # sin cambios: se conserva
    assert main(arg[:-4] + ["--diametro-mm", "TK-1=50", "--charco-m", "TG-1=15"]) == 0
    assert not cargar(ruta).resultados_consecuencias[0].confirmado_hitl3


def test_resultados_opcionales_modelo_y_niveles(exp_esc, tmp_path):
    cols = R.COLUMNAS + ["modelo", "rad_12_5_kw_m2", "sob_3_psi", "tlv_15min", "tlv_8h"]
    f = _csv(tmp_path / "o.csv", [["TK-1-PC", "ft", 100, "", "", "", "", "", "dardo", 50, 10, "", 5]], cols)
    r = R.validar(f, exp_esc)[0]
    assert r.modelo == "dardo" and abs(r.rad_12_5_kw_m2_m - 15.24) < 1e-9 and r.tlv_15min_m is None and r.tlv_8h_m > 0
