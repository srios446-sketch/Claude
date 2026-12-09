"""omega dato poner/ver y --escalas."""
import json
from pathlib import Path

import pytest

from omega.arsh import hazop as H
from omega.cli import main
from omega.expediente.io import cargar


@pytest.fixture
def exp(tmp_path):
    ruta = tmp_path / "expediente.json"
    assert main(["--expediente", str(ruta), "nuevo", "--nombre", "P"]) == 0
    return ruta


def cli(exp, *a):
    return main(["--expediente", str(exp), *map(str, a)])


def test_poner_valido_con_procedencia(exp):
    assert cli(exp, "dato", "poner", "fechas.fecha_arsh", "2026-06-01", "--persona", "Ana", "--fuente", "oficio.pdf") == 0
    e = cargar(exp)
    assert str(e.fechas.fecha_arsh) == "2026-06-01"
    p = e.procedencia["fechas.fecha_arsh"]
    assert p.fuentes[0].archivo == "oficio.pdf" and "Ana" in p.fuentes[0].ubicacion and not p.confirmado_hitl1
    assert cli(exp, "dato", "ver", "fechas.fecha_arsh") == 0


def test_tipo_invalido_no_escribe(exp, capsys):
    antes = Path(exp).read_text()
    assert cli(exp, "dato", "poner", "fechas.fecha_arsh", "no-es-fecha", "--persona", "Ana") == 1
    assert cli(exp, "dato", "poner", "ubicacion.inventada", "x", "--persona", "Ana") == 1
    assert cli(exp, "dato", "poner", "sustancias.3.hds", "x", "--persona", "Ana") == 1
    assert Path(exp).read_text() == antes
    assert "RECHAZADO" in capsys.readouterr().err


def test_confirmado_no_se_pisa_sin_confirmo(exp):
    assert cli(exp, "dato", "poner", "proyecto.curr", "A1", "--persona", "Ana", "--confirmo") == 0
    assert cli(exp, "dato", "poner", "proyecto.curr", "B2", "--persona", "Beto") == 1
    assert cargar(exp).proyecto.curr == "A1"
    assert cli(exp, "dato", "poner", "proyecto.curr", "B2", "--persona", "Beto", "--confirmo") == 0
    e = cargar(exp)
    assert e.proyecto.curr == "B2" and e.procedencia["proyecto.curr"].confirmado_por == "Beto"


def test_lista_por_indice(exp):
    e = cargar(exp)
    from omega.expediente.modelo import Sustancia
    e.sustancias.append(Sustancia(nombre="Gasolina"))
    from omega.expediente.io import guardar
    guardar(e, exp)
    assert cli(exp, "dato", "poner", "sustancias.0.hds", "HDS.pdf", "--persona", "Ana") == 0
    e = cargar(exp)
    assert e.sustancias[0].hds == "HDS.pdf" and "sustancias[Gasolina].hds" in e.procedencia


def test_escalas_propias(exp, tmp_path):
    esc = H.escalas()
    esc["fuentes"] = {k: "Fuente de prueba" for k in esc["fuentes"]}
    buena = tmp_path / "e.json"
    buena.write_text(json.dumps(esc))
    assert H.pendiente(H.escalas(buena)) == []
    mala = tmp_path / "mala.json"
    mala.write_text(json.dumps({"estado": "x"}))
    assert cli(exp, "arsh", "generar", "--salida", tmp_path / "a", "--escalas", mala) == 1
    assert cli(exp, "ppa", "generar", "--salida", tmp_path / "p", "--escalas", tmp_path / "no_existe.json") == 1


def test_organigrama_se_captura(exp):
    v = '[{"puesto": "Gerente", "nombre": "Ana Ficticia", "reporta_a": "Director"}]'
    assert cli(exp, "dato", "poner", "organigrama", v, "--persona", "Ana") == 0
    assert cargar(exp).organigrama[0].reporta_a == "Director"
    assert cli(exp, "dato", "poner", "organigrama", '[{"puesto": "Sin nombre"}]', "--persona", "Ana") == 1
