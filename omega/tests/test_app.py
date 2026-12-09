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


def test_app_pestanas_nuevas_y_borrador_sin_llave(tmp_path, monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.text_input(key="carpeta").set_value(str(tmp_path / "p"))
    at.text_input(key="nombre_proyecto").set_value("Proyecto prueba")
    at.button(key="crear").click().run()
    assert not at.exception
    assert {"HAZOP", "MIA", "ARSH/PPA"} <= {t.label for t in at.tabs}
    assert at.button(key="hz_borrador").disabled
    assert at.button(key="hz_importar").disabled  # sin archivo
    at.button(key="gen_mia").click().run()  # expediente vacío: el motivo se muestra, sin excepción
    at.button(key="gen_ARSH").click().run()
    assert not at.exception
    assert len(at.error) >= 1
    assert "MIA" in at.selectbox(key="ins_val").options and "PPA" in at.selectbox(key="ins_val").options
