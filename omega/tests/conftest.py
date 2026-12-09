import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import sinteticos  # noqa: E402

from omega.expediente.modelo import Expediente  # noqa: E402
from omega.ingesta import consolidar, extraer_carpeta  # noqa: E402


@pytest.fixture(scope="session")
def carpeta_proyecto(tmp_path_factory) -> Path:
    """Carpeta con PDF, DOCX, XLSX y KML de un proyecto FICTICIO (generados al vuelo)."""
    return sinteticos.crear_carpeta(tmp_path_factory.mktemp("proyecto_ficticio"))


@pytest.fixture
def expediente_ingestado(carpeta_proyecto) -> Expediente:
    res = consolidar(Expediente(), extraer_carpeta(carpeta_proyecto).candidatos)
    assert not res.conflictos_nuevos and not res.rechazados
    return res.expediente
