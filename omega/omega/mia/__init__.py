"""H6 · Ensamblador de la MIA-P (sector hidrocarburos). Arma lo que sale del expediente; lo demás va como HITL."""
from omega.sasisopa.generador import DatosFaltantes

from .generador import cargar_estructura, cuartillas, generar_mia, validar_resumen

__all__ = ["generar_mia", "cargar_estructura", "cuartillas", "validar_resumen", "DatosFaltantes"]
