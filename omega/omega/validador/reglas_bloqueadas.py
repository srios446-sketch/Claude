"""Las 7 reglas BLOQUEADAS por la auditoría H1: devuelven ADVERTENCIA con el motivo, nunca PASA."""

from .base import Severidad as S, TODOS, bloqueada

bloqueada("B01", "Prevención MIA en '10 días hábiles'", {"MIA"}, S.P1, "LFPA 17-A párr. 2 (H-2)",
          "contradice LFPA 17-A (primer tercio del plazo); la ficha CNARTyS no se pudo verificar y la base del "
          "primer tercio (82 naturales vs 60 hábiles) está POR CONFIRMAR")
bloqueada("B02", "Silencio = negativa ficta en todos los trámites / no hay afirmativa ficta", TODOS, S.P2,
          "LFPA 17; REIA 33 último párr. (H-1)",
          "falso para el informe preventivo fr. I (REIA 33: efecto positivo); la base debe corregirse antes de automatizar")
bloqueada("B03", "Montos LFD 194-H como 'cuota 2026/2027'", {"MIA"}, S.P1, "LFD 194-H (H-3)",
          "Anexo 19 RMF no verificado; fuentes internas contradictorias (Anexo 4 vs 19); exigir comprobante con "
          "la cuota del año de ingreso")
bloqueada("B04", "Monto del aprovechamiento SASISOPA", {"SASISOPA"}, S.P1, "sin fuente en la base",
          "sin fuente; monto POR CONFIRMAR")
bloqueada("B05", "Negativa de la MIA por 'riesgo A residual'", {"MIA", "ARSH", "ERA"}, S.P1,
          "causas_rechazo #19 (H-5)", "sin fundamento normativo para el ER dentro de la MIA")
bloqueada("B06", "Negativa Ind. por 'no atender observaciones' citando DACG Ind. 21", {"SASISOPA"}, S.P1,
          "DACG Ind. art. 21 (H-8)", "el texto solo dice 'no satisfacer requisitos'; la causal expresa está en DACG Com. 12")
bloqueada("B07", "Entrega del informe de auditoría externa tras eliminarse 00-029", {"SASISOPA"}, S.P2,
          "DACG Com. art. 39; Acuerdo DOF 02-11-2026", "régimen POR CONFIRMAR")
