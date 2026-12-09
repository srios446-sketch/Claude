"""Catálogo de homoclaves verificado en la auditoría H1 (2026-12-09)."""

from __future__ import annotations

import re

# MIA: homoclave → (modalidad, con_aar)
MIA = {
    "015-A": ("particular", False),
    "015-C": ("particular", True),
    "015-B": ("regional", True),
    "024": ("regional", False),
}
IP = {"00-041": "Informe preventivo", "00-038": "Exención de MIA", "00-017": "Cambio de titular"}
SASISOPA = {"00-021": "industrial", "00-022": "industrial", "01-005": "comercial", "01-006": "comercial",
            "01-007": "comercial", "01-008": "comercial"}
ERA = {"00-032": "ERA en operación"}
PPA = {"00-030": "PPA"}
ELIMINADAS_2026 = {"00-026", "00-028", "00-029"}  # Acuerdo DOF 02-11-2026 art. 2o

PERMITIDAS = {
    "MIA": set(MIA) | set(IP),
    "ERA": set(ERA),
    "PPA": set(PPA),
    "SASISOPA": set(SASISOPA),
    "ARSH": set(ERA) | set(PPA) | set(SASISOPA),
}


def normalizar_homoclave(h: str | None) -> str | None:
    """'ASEA-00-015-A' → '015-A'; 'ASEA-00-041' → '00-041'; 'ASEA-01-005' → '01-005'."""
    if not h:
        return None
    h = h.strip().upper().replace(" ", "")
    h = re.sub(r"^ASEA-", "", h)
    h = re.sub(r"^00-(?=\d{3}-?[A-C]?$)", "", h) if re.fullmatch(r"00-(015|024)(-[A-C])?", h) else h
    return h


def modalidad_tramite(t) -> str | None:
    """Modalidad declarada por el trámite (campo `modalidad`) o la que fija su homoclave; None si no hay ninguna."""
    return t.modalidad or MIA.get(normalizar_homoclave(t.homoclave) or "", (None,))[0]
