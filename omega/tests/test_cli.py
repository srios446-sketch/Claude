import shutil

import sinteticos as S

from omega.cli import main
from omega.expediente.io import cargar


def test_flujo_cli(carpeta_proyecto, tmp_path, capsys):
    exp = str(tmp_path / "expediente.json")
    assert main(["--expediente", exp, "nuevo", "--nombre", S.NOMBRE, "--tipo", "estacion_servicio"]) == 0
    assert main(["--expediente", exp, "nuevo"]) == 1  # no sobrescribe
    assert main(["--expediente", exp, "faltantes", "--instrumento", "ARSH"]) == 1
    assert main(["--expediente", exp, "ingesta", str(carpeta_proyecto)]) == 0
    out = capsys.readouterr().out
    assert "conflictos nuevos: 0" in out
    assert cargar(exp).proyecto.rfc == S.RFC
    assert main(["--expediente", exp, "conflictos"]) == 0
    capsys.readouterr()
    assert main(["--expediente", exp, "faltantes", "--instrumento", "MIA"]) == 1
    assert "ubicacion.direccion" in capsys.readouterr().out
    assert main(["--expediente", exp, "resumen", "--salida", str(tmp_path / "r.md")]) == 0
    assert "Expediente maestro" in (tmp_path / "r.md").read_text()


def test_cli_conflicto_y_resolucion(carpeta_proyecto, tmp_path, capsys):
    carpeta = tmp_path / "p"
    shutil.copytree(carpeta_proyecto, carpeta)
    S.crear_xlsx(carpeta / "inventario_rev_B_FICTICIO.xlsx", inventario_gasolina=80000)
    exp = str(tmp_path / "expediente.json")
    assert main(["--expediente", exp, "ingesta", str(carpeta)]) == 1
    capsys.readouterr()
    assert main(["--expediente", exp, "conflictos"]) == 1
    out = capsys.readouterr().out
    assert "C001" in out and "inventario_rev_B_FICTICIO.xlsx" in out
    assert main(["--expediente", exp, "resolver", "C001", "--valor", '{"valor": 60000, "unidad": "L"}',
                 "--persona", "Revisor Ficticio"]) == 0
    assert main(["--expediente", exp, "conflictos"]) == 0


def test_cli_sin_expediente(tmp_path):
    assert main(["--expediente", str(tmp_path / "no.json"), "conflictos"]) == 2
