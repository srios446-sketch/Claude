from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).parent.parent / "omega" / "app" / "main.py")


def test_app_crear_expediente_y_faltantes(tmp_path):
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception
    at.text_input(key="carpeta").set_value(str(tmp_path / "p"))
    at.text_input(key="nombre_proyecto").set_value("Proyecto prueba")
    at.button(key="crear").click().run()
    assert not at.exception
    assert (tmp_path / "p" / "expediente.json").exists()
    assert any("Faltantes" in s.value or "faltantes" in s.value for s in at.subheader)
    assert not at.error
