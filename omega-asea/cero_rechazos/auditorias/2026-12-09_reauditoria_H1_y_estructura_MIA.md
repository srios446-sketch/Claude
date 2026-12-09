## Reporte de auditoría · Re-auditoría H1 (3 P1) + estructura MIA-P

**Fecha:** 09-12-2026 · **Auditor:** independiente (no redactó los archivos auditados)
**Alcance A:** solo los 3 P1 del reporte `2026-12-09_H1_base_conocimiento.md` (H-1 ficta, H-2 LFPA 17-A, H-3 cuotas LFD), con grep en todo `omega-asea/` (excluidas las auditorías).
**Alcance B:** `omega/omega/mia/estructura.json` (8 capítulos, 33 subapartados) contra la **Guía para la presentación de la MIA del Sector Hidrocarburos, Modalidad Particular** (ASEA), archivo `014_GU_A_MIA_SH_PARTICULAR.pdf`, gob.mx file/1059319. Es la que cita `01_fundamentos/fundamentos.md:122-126` y la que aparece en la página oficial de Guías ASEA (guias.html l.360). Copia oficial leída: `scratchpad/descargas/oficiales/014_GU_A_MIA_SH_PARTICULAR.txt`. Guía **no normativa** (l.16); lo exigible es REIA art. 12 fr. I-VIII.

---

## Reporte de auditoría
### Veredicto
**A) Re-auditoría H1 — Estado:** FALLA · **Confianza:** alta · **Bloqueadores (P1):** 3 (uno por punto; los tres se corrigieron solo en parte). **Superado por la "Verificación final A" al final de este reporte: PASA.**
**B) Estructura MIA — Estado:** FALLA · **Confianza:** alta · **Bloqueadores (P1):** 2

### A. Estado de los 3 P1
| # | P1 original | Estado | Evidencia |
|---|---|---|---|
| H-1 | Ficta: "ninguna norma otorga afirmativa ficta" | **PARCIAL → sigue abierto** | Corregido en `matriz_legal.md:15`. Lo verifiqué contra REIA art. 33 (REIA.txt l.1095: "en un plazo no mayor a veinte días"; l.1117-1121: efecto positivo si el IP está totalmente regulado por NOM). **Contradicción residual:** `admision_y_rechazo.md:17` incluye ASEA-00-041 (IP) en la sección 1 y `:61` dice para esa sección "Silencio: negativa ficta (LFPA 17)", sin la excepción. `fundamentos.md:116-117` sigue apoyándose en un criterio del TFJA [B] con POR CONFIRMAR cuando la regla está en el REIA 33 |
| H-2 | Prevención LFPA 17-A, primer tercio | **PARCIAL → sigue abierto** | Corregido en `matriz_legal.md:38`, `02_cursos:45,124` y `pipeline_MIA.md:127`. **Residual:** `admision_y_rechazo.md:41` (prevención de la MIA) no menciona el primer tercio, y el único número que da es "La ficha CNARTyS **reportaría** 10 días hábiles para prevenir (POR CONFIRMAR)". Es lenguaje de duda y vuelve a la regla de 10 días. **Paráfrasis inexacta** en matriz:38 y cursos:45,124: dicen "10 días hábiles solo cuando no haya plazo de resolución", pero LFPA_vig.txt l.362-363 dice "de no requerirse resolución alguna". Un trámite sin plazo específico sí tiene plazo (LFPA 17: 3 meses), así que le aplica el primer tercio. Los cursos además omiten "Salvo que en una disposición de carácter general se disponga otro plazo" (l.361) |
| H-3 | Cuotas LFD sin año | **PARCIAL → sigue abierto** | Corregido en `matriz_legal.md:39` y `admision_y_rechazo.md:29`. **Residual:** `pipeline_MIA.md:13` sigue titulado "**Derechos 2026**"; `pipeline_MIA.md:179` (F9) sigue diciendo "cuotas 2026 según **RMF Anexo 4** (DOF 28-12-2025)", que es la misma contradicción Anexo 4 vs Anexo 19 del H-3; `03_pipelines/resumen.md:5` dice "Derechos 2026: $48,339 / $96,680 / $145,022" |

### B. Estructura MIA vs Guía 014 (índice oficial)
**Capítulos:** los 8 coinciden en número y orden con REIA 12 fr. I-VIII y con la guía → VERIFICADO. Diferencias de título menores (P3): cap. I "promovente" vs "Regulado"; cap. VIII termina "que sustentan la información" (texto del REIA) vs "los resultados de la MIA" (texto de la guía).

**Subapartados: 33 en el JSON vs ~60 en la guía.** El JSON agrupa y renumera, así que sus ids no coinciden con los de la guía.

| Cap. | Guía (línea del .txt) | JSON | Falta / sobra / mal numerado |
|---|---|---|---|
| I | I.1.1-I.1.5 (l.99-207), I.2.1-I.2.5 (l.231-259), I.3.1-I.3.5 (l.282-299) | I.1-I.4 | **Faltan** I.1.4 vida útil, I.1.5 síntesis (Tabla 5), I.2.1.1 objeto social, I.2.3 **CURR**, I.3.1-I.3.2 razón social y RFC/CURP del responsable, I.3.4 dirección. **Mal numerado:** JSON I.4 = guía I.3.5 (escrito bajo protesta) |
| II | II.1.1-II.1.4, II.5.1-II.5.3, II.6, II.7, II.8.1-II.8.6, II.9, II.9.1 (l.370-1263). La propia guía salta de II.1 a II.5 | II.1-II.7 | **Faltan** II.1.1 selección del sitio, II.1.2 inversión, **II.5.2 CUSTF** (REIA 14, normativo), II.6 características particulares, II.8.5 obras provisionales, II.8.6 explosivos. **Mal numerados:** JSON II.2 = guía II.5.1; II.3 = II.7+II.8; II.6 = II.9+II.5.3 |
| III | III.1-III.11 (l.1346-1601) | III.1-III.4 | **Faltan** III.1 convenios/tratados (CITES), III.2 CPEUM, III.7 zonas de restauración, III.9 bandos municipales, III.10 PND, **III.11 DACG ASEA**. **Mal numerados:** JSON III.2 POET = guía III.5; III.3 PDU = III.6; III.4 ANP = III.8 |
| IV | IV.1, IV.1.1, IV.2.1-IV.2.4, IV.3, IV.4, IV.5 (l.1677-2524) | IV.1-IV.5 | **Faltan** IV.1.1 área de influencia (explícita), IV.2.3 **paisaje**, IV.3 **cambio climático**, IV.4 **capacidad de carga**. **Mal numerados:** JSON IV.2/3/4 = guía IV.2.1/2.2/2.4 |
| V | V.1, V.1.1, V.2, V.2.1, V.3, V.4, V.5 (l.2668-3072) | V.1-V.3 | **Faltan** V.2.1 indicadores (incl. cambio climático) y **V.5 Conclusiones**. **Mal numerados:** JSON V.1 = guía V.1.1; JSON V.3 junta V.2+V.3+V.4 |
| VI | VI.1-VI.5 (l.3146-3411) | VI.1-VI.2 | **Faltan** VI.1 jerarquía de mitigación, VI.3 cambio climático, **VI.5 información para montos de fianzas**. **Mal numerado:** JSON VI.2 = guía VI.4 (el fundamento lo cita bien) |
| VII | VII.1-VII.5 (l.3500-3563) | VII.1-VII.2 | **Falta** VII.4 pronóstico ambiental. JSON VII.1 junta VII.1-VII.3; JSON VII.2 = guía VII.5 |
| VIII | VIII.1.1-VIII.1.7, VIII.2, VIII.3 (l.3629-3833) | VIII.1-VIII.6 | **Faltan** versión pública testada (VIII.1.1, l.3640-3730), VIII.1.6 **programas de manejo** (rescate de flora y fauna, reforestación), VIII.1.7 bibliografía, VIII.2 glosario. **Cita errónea:** JSON VIII.5 "Memorias" cita VIII.1.4, que en la guía es **Videos**; memorias = **VIII.1.5** (l.3773). JSON VIII.6 laboratorio EMA = VIII.1.5 inciso e) (l.3792), correcto. Ambigüedad: la guía repite la "Tabla 5" (l.214 síntesis; l.789 Lambert); el JSON II.1 y VIII.2 deben citar "II.5.1, Tabla 5 (CCL)" |

**Clasificación (expediente / capa oficial / HITL):**
| Id JSON | Clasificación | Problema | Severidad |
|---|---|---|---|
| II.3 Etapas | expediente | La guía II.8.1-II.8.4 pide describir las actividades de cada etapa; el expediente solo aporta fechas → expediente + HITL | P2 |
| III.3 PDU | capa oficial | Los PDU son municipales y no hay una capa federal uniforme → HITL (documento municipal) | P2 |
| III.2 POET / III.4 ANP | capa oficial | La capa sirve para el traslape; la vinculación (análisis de criterios) es HITL jurídico → capa oficial + HITL | P2 |
| IV.1 Sistema ambiental | capa oficial | La guía (l.1693 ss.) pide delimitar **y justificar** el SA → HITL con capas de apoyo | P2 |
| VIII.1 Resumen ejecutivo | expediente | El resumen debe sintetizar impactos, medidas y pronóstico (contenido HITL); con datos del expediente solamente queda incompleto → expediente + HITL | P2 |
| VIII.2 Cartografía | expediente | La guía VIII.1.2 (l.3747) exige señalar **SA, AI y AP**; el SA y el AI no están en el expediente → expediente + capa + HITL | P2 |
| V.2 Matriz de Leopold | expediente | Aceptable como esqueleto (magnitud e importancia vacías), pero requiere la validación HITL de las interacciones | P3 |
| I.4, II.6, II.7, IV.2, IV.3, V.1, V.3, VI.*, VII.*, VIII.3-6 | HITL | Correcto | — |

### Verificación de citas
| Cita | Ubicación | ¿Existe? | ¿Coincide? | Nota |
|---|---|---|---|---|
| REIA 33 último párr. | REIA.txt l.1095, l.1117-1121 | Sí | Sí ("veinte días"; efecto positivo IP fr. I) | matriz:15 correcta |
| LFPA 17-A párr. 2 | LFPA_vig.txt l.361-367 | Sí | **No** la paráfrasis "sin plazo de resolución" | ver H-2 |
| Guía 014 vigente | guias.html l.360 (gob.mx/asea) | Sí | Sí | file/1059319 |
| Guía 014 índice I-VIII | .txt l.94-3833 | Sí | — | base de la tabla B |
| JSON VIII.5 → "VIII.1.4" | .txt l.3766 | Existe, pero es Videos | **No** | corregir a VIII.1.5 |
| JSON VI.2 → "VI.4, Tabla 2" | .txt l.3297, l.3339 | Sí | Sí | — |
| JSON VIII.3 → "VIII.1.2" (elabora, revisa, autoriza) | .txt l.3750-3751 | Sí | Sí | — |
| JSON VIII.4 → "VIII.1.3" | .txt l.3758 | Sí | Sí | — |
| JSON VIII.1 → "VIII.1.1" (20 cuartillas) | .txt l.3732 | Sí | Sí | — |

Revisadas 9; fallidas 2.

### Hallazgos
**Parte A**
- → **[P1] A-1 Ficta residual.** — evidencia: `admision_y_rechazo.md:17` + `:61`. — corrección: en `:61` escribir "Silencio: negativa ficta (LFPA 17) en MIA; **excepción IP ASEA-00-041** con obras totalmente reguladas por NOM: si no se notifica en 20 días, la obra puede realizarse (REIA 33 últ. párr.)". Ajustar también `:10` y `:153`: "en los tres (MIA, ARSH, SASISOPA); IP: ver REIA 33".
- → **[P1] A-2 Prevención MIA residual.** — evidencia: `admision_y_rechazo.md:41`. — corrección: reemplazar por "prevención una sola vez, dentro del **primer tercio del plazo de respuesta** (LFPA 17-A párr. 2; 82 días naturales → 28 días, la fracción cuenta como día completo); base 82 naturales vs 60 hábiles POR CONFIRMAR". Borrar "reportaría 10 días hábiles".
- → **[P1] A-3 Cuotas con año.** — evidencia: `pipeline_MIA.md:13`, `:179`; `resumen.md:5`. — corrección: en l.13 cambiar "Derechos 2026" por "Derechos (texto LFD consolidado DOF 13-11-2026)". En l.179 sustituir "cuotas 2026 según RMF Anexo 4 (DOF 28-12-2025)" por "cuota del ejercicio: Anexo 19 RMF vigente al pagar (POR CONFIRMAR)". En `resumen.md:5`, quitar "2026" y agregar "(confirmar Anexo 19 RMF)".
- → **[P2] A-4 Paráfrasis de LFPA 17-A.** — `matriz_legal.md:38`, `02_cursos:45,124`. — corrección: cambiar "solo sin/cuando no haya plazo de resolución" por "solo **de no requerirse resolución alguna**", agregar "salvo disposición de carácter general con otro plazo" y cambiar "≈ 28" por "28".
- → **[P2] A-5** `fundamentos.md:116-117`: fundar el IP fr. I en el REIA 33 [V] y cerrar el POR CONFIRMAR 7, o dejar el TFJA solo como apoyo.
- → **[P3] A-6** `matriz_legal.md:39` y `admision_y_rechazo.md:29`: la frase "confirmar Anexo 19" aparece duplicada; dejar una. `matriz_legal.md:161`: agregar la excepción del IP.

**Parte B**
- → **[P1] B-1 Cobertura incompleta del índice oficial.** Faltan alrededor de 27 subapartados de la guía (tabla B). Los críticos: **II.5.2 CUSTF** (REIA 14), **III.11 DACG** y III.1 tratados, **IV.3 cambio climático / IV.4 capacidad de carga**, **V.5 conclusiones**, **VI.5 fianzas**, **VII.4 pronóstico**, **versión pública testada** y **programas de manejo**. Si la MIA se arma con esta estructura, es muy probable la información adicional (REIA 22) o la prevención. — corrección: en `omega/omega/mia/estructura.json`, agregar los subapartados faltantes con id = numeración de la guía y `fuente` asignada (CUSTF condicional con `aplica_si`).
- → **[P1] B-2 La estructura se declara sin contrastar.** — evidencia: `estructura.json:4` ("Contraste con el PDF de la guía: POR CONFIRMAR"). Una plantilla que genera documentos para ingresar no puede llevar POR CONFIRMAR. — corrección: renumerar los ids a la numeración de la guía (p. ej. I.4→I.3.5, II.2→II.5.1, III.2→III.5, III.3→III.6, III.4→III.8, IV.2→IV.2.1, IV.3→IV.2.2, IV.4→IV.2.4, VI.2→VI.4, VII.2→VII.5), citar la guía con su liga file/1059319 y quitar el POR CONFIRMAR.
- → **[P2] B-3** `estructura.json` VIII.5: cambiar "VIII.1.4" por "VIII.1.5".
- → **[P2] B-4** Reclasificar II.3, III.2-III.4, IV.1, VIII.1 y VIII.2 según la tabla de clasificación (fuente mixta con HITL obligatorio).
- → **[P2] B-5** II.1/VIII.2: precisar "II.5.1, Tabla 5 (CCL)", porque la guía repite el número de tabla.
- → **[P3] B-6** Título del cap. I: usar "Regulado" o "promovente" de forma coherente con `fundamentos.md`.
- **Sólido:** 8 capítulos en el orden de REIA 12; I.4 carta responsiva como HITL; VI.2 (PVA, Tabla 2), VIII.1 (20 cuartillas), VIII.3 y VIII.4 citados correctamente.
- **Integridad:** no encontré instrucciones dirigidas al auditor en los archivos revisados.

### Pre-mortem
1. **IP de una estación de servicio** sin respuesta a los 20 días; el validador lee admision:61 ("negativa ficta") y el cliente no arranca obra que podía arrancar → A-1.
2. **Prevención de la MIA el día 25**; admision:41 sugiere 10 días, se tacha de extemporánea, no se desahoga y se desecha → A-2.
3. **Pago en enero de 2027** con montos "Derechos 2026" de pipeline_MIA y resumen → prevención por pago → A-3.
4. **MIA de un ducto con CUSTF** armada con estructura.json, sin II.5.2 → información adicional o integración incompleta (REIA 14) → B-1.
5. **MIA sin VI.5 (fianzas) ni V.5 / VII.4** → la ASEA pide información adicional para fijar garantías y para el pronóstico → B-1.

### POR CONFIRMAR pendientes
- → Base del primer tercio en la MIA (82 naturales vs 60 hábiles): ficha CNARTyS inaccesible.
- → Cuota del Anexo 19 RMF vigente al pagar.
- → `estructura.json:4` contraste con la guía (este reporte lo hace; falta aplicarlo).

### Preguntas abiertas
- ¿La versión regional (015_GU_A) necesita su propio JSON? No la revisé: solo audité la modalidad particular.

### Recomendación
**PEDIR CAMBIOS.** A: tres correcciones puntuales (admision:41, admision:61, pipeline_MIA:13/179 + resumen:5) cierran los P1. B: renumerar `estructura.json` a la numeración de la guía 014, agregar los subapartados faltantes y quitar el POR CONFIRMAR.

---

## Verificación final A (09-12-2026, después de las correcciones del orquestador)

**Estado:** PASA · **Confianza:** alta · **Bloqueadores (P0/P1 abiertos):** 0
**Alcance:** solo los residuales A-1 a A-3 y A-4, más un grep en `omega-asea/` (excluida `cero_rechazos/`) de "ficta", "primer tercio", "reportaría", "requerirse resolución", "plazo de resolución", "Derechos 202x", "cuota 202x" y "RMF Anexo". La parte B no se tocó.

| Residual | Ubicación | Estado | Texto actual (resumen) |
|---|---|---|---|
| A-1 ficta | `admision_y_rechazo.md:10` | CERRADO | Negativa ficta en los tres + excepción IP 00-041 totalmente regulado por NOM: 20 días, efecto positivo (REIA 33). Coincide con REIA.txt l.1095 y l.1117-1121 |
| A-1 ficta | `admision_y_rechazo.md:61` | CERRADO | Misma excepción en la sección 1 (que incluye 00-041) |
| A-1 ficta | `admision_y_rechazo.md:153` | CERRADO | La versión para escuchar incluye la excepción |
| A-2 prevención | `admision_y_rechazo.md:41` | CERRADO | Primer tercio del plazo de resolución; 10 días hábiles "solo de no requerirse resolución alguna". Se eliminó "reportaría" |
| A-4 paráfrasis | `matriz_legal.md:38` | CERRADO | "solo de no requerirse resolución alguna" (LFPA_vig.txt l.362-363) + regla por homoclave |
| A-4 paráfrasis | `02_cursos/cursos_e_instructivos.md:45`, `:124` | CERRADO | "solo de no requerirse resolución alguna" |
| A-3 cuotas | `pipeline_MIA.md:13` | CERRADO | "Derechos (LFD 194-H)", sin año; cuota del año POR CONFIRMAR en el Anexo 19 RMF |
| A-3 cuotas | `pipeline_MIA.md:179` | CERRADO | F9: "cuotas según Anexo 19 de la RMF vigente al pagar". Desapareció la contradicción con el "Anexo 4" |
| A-3 cuotas | `03_pipelines/resumen.md:5` | CERRADO | "Derechos (texto LFD; cuota del año POR CONFIRMAR en Anexo 19 RMF vigente al pagar)" |

**Grep de contradicciones residuales: ninguna contradice las reglas corregidas.** Restos no bloqueantes:
- → **[P2]** `matriz_legal.md:38` y `admision_y_rechazo.md:41` todavía dicen "≈ 28 días". Por LFPA 17-A, la fracción se computa como día completo: escribir "28 días naturales (si la base es 82 naturales; base POR CONFIRMAR)". Los cursos `:45,124` no transcriben "Salvo que en una disposición de carácter general se disponga otro plazo"; remiten a 05_legal, que sí aplica la regla por homoclave.
- → **[P2]** `fundamentos.md:117` y `:356` siguen fundando el IP en un criterio del TFJA [B] con POR CONFIRMAR, en lugar del REIA 33 [V]. No es contradictorio, pero su fundamento es más débil que el de matriz y admision.
- → **[P3]** `fundamentos.md:118,351` e `insumos.md:364,474` dicen "cuota 2026 POR CONFIRMAR". Es coherente con la regla (no da montos como cuota del año); conviene cambiarlo a "cuota del año (Anexo 19 RMF)".
- → **[P3]** `matriz_legal.md:161`: "en los tres trámites, negativa ficta" es correcto (el IP no es uno de los tres), pero falta mencionar la excepción del IP, como sí hace admision:153.

**Veredicto A: PASA.** Los 3 P1 del H1 están cerrados con evidencia y no queda ninguna mención contradictoria. **Veredicto B: sin cambio (FALLA, pendiente del constructor).**
