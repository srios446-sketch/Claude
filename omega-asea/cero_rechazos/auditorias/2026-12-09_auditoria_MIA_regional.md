## Reporte de auditoría: MIA Regional (ASEA-00-024 / 00-015-B) contra estructura.json (particular)

Alcance: ubicar la guía oficial regional, comparar su índice con `omega/omega/mia/estructura.json` y REIA art. 13 vs art. 12. No hay `estructura_regional.json` que auditar; esto es un estudio previo, no una aprobación.

### Veredicto
**Estado:** INCOMPLETO (no existe estructura regional; la guía oficial sí quedó localizada y leída completa)
**Confianza:** alta (leí las 72 páginas de la guía y los arts. 10-13 del REIA en la fuente primaria)
**Bloqueadores (P0/P1 abiertos):** 1 (P0: usar `estructura.json` para una MIA regional produce un índice distinto al oficial en caps. II, IV y V)

### 1) Guía oficial
- Título: "Guía para la presentación de la Manifestación de Impacto Ambiental del Sector Hidrocarburos. Modalidad Regional" (72 pp., ASEA/SEMARNAT).
- URL: https://www.gob.mx/cms/uploads/attachment/file/1059321/015_GU_A_MIA_SH_REGIONAL.pdf (abierto y leído por el auditor).
- Fecha: **18-11-2025**, tomada de los metadatos del PDF (`CreationDate D:20251118123243`). La portada y el cuerpo **no imprimen fecha**. No abrí la página de gob.mx que la aloja, así que la fecha de publicación en el sitio queda **no verificada**; la de metadatos es la de generación del archivo.
- La guía dice de sí misma que es "meramente orientativa" y "no crea ni extingue derechos" (p. 2).
- `pipeline_MIA.md` F5 apunta a otra URL (`file/789437/Gu_a_MIA-R.pdf`) marcada POR CONFIRMAR. Está desactualizada frente a `fundamentos.md` F11 (file 1059321, verificada).

### REIA art. 13 vs art. 12 (texto de diputados.gob.mx, última reforma DOF 31-10-2014, pp. 12-13)
| Fr. | Art. 12 (particular) | Art. 13 (regional) | Cambia |
|---|---|---|---|
| I | Datos generales del proyecto, promovente y responsable | Igual | No |
| II | Descripción del proyecto | Descripción de las obras o actividades y, en su caso, de los programas o planes parciales de desarrollo | Sí |
| III | Vinculación con ordenamientos jurídicos... y, en su caso, uso del suelo | Vinculación con los instrumentos de planeación y ordenamientos jurídicos aplicables | Sí |
| IV | Sistema ambiental y problemática en el área de influencia | **Sistema ambiental regional** y señalamiento de **tendencias del desarrollo y deterioro de la región** | Sí |
| V | Identificación, descripción y evaluación de impactos | ... impactos, **acumulativos y residuales, del sistema ambiental regional** | Sí |
| VI | Medidas preventivas y de mitigación | **Estrategias** para la prevención y mitigación de impactos acumulativos y residuales del SAR | Sí |
| VII | Pronósticos ambientales y, en su caso, alternativas | Pronósticos ambientales **regionales** y, en su caso, alternativas | Sí |
| VIII | Instrumentos metodológicos que sustentan la información señalada en las fracciones anteriores | ... que sustentan **los resultados de la MIA** | Redacción |

Nota: el art. 13 V dice "acumulativos y residuales"; "sinérgicos" aparece en el art. 11 fr. IV y en la guía (cap. V). El art. 11 define cuándo es regional (parques industriales, conjunto de obras en plan o región ecológica, impactos acumulativos, sinérgicos o residuales).

### 2) Índice regional vs estructura.json
Mismos números y títulos casi iguales: **cap. I** (I.1.1 a I.3.5), **cap. III** (en la regional los apartados son a) a k), 11 como III.1 a III.11, mismo orden), **cap. VI** (VI.1 a VI.5, solo cambia el título del capítulo), **cap. VII** (VII.1 a VII.5, los escenarios son del SAR) y **cap. VIII** (VIII.1.1 a VIII.1.7, VIII.2).

Cambian de forma estructural:

**Cap. II** (título: "Descripción de las obras o actividades y, en su caso, de los programas o planes parciales de desarrollo"). La numeración difiere por completo; no hay salto II.1 a II.5:
II.1 Información general del proyecto; II.1.1 Ubicación física y dimensiones (CCL, SHP/KML, Tablas 5-7); II.1.2 Criterios de selección del sitio (técnicos, ambientales, **sinérgicos**, socioeconómicos, socioculturales, más análisis comparativo de alternativas); II.1.3 Inversión requerida; II.1.4 Urbanización y servicios; II.2 Características particulares; II.2.1 Programa general de trabajo; II.2.2 Preparación del sitio (CUSTF, Tablas 8-9); II.2.3 Obras y actividades provisionales; II.2.4 Construcción; II.2.5 Operación y mantenimiento; II.2.6 Desmantelamiento y abandono; II.2.7 Explosivos; II.2.8 RP, RME, emisiones (GEI/CO2eq) y aguas residuales (Tablas 10-12); II.2.9 Otras sustancias; **II.2.10 Otros proyectos** (nuevo).

**Cap. IV** ("Descripción del sistema ambiental regional y señalamiento de tendencias del desarrollo y deterioro de la región"):
IV.1 Delimitación del **SAR**; IV.1.1 Delimitación del AI; **IV.2 Caracterización y análisis del SAR** (encabezado nuevo; la guía prohíbe usar como SAR los radios de estudios de riesgo y los límites político-administrativos); IV.2.1 Aspectos abióticos; IV.2.2 Aspectos bióticos (incluye servicios ecosistémicos); IV.2.3 Paisaje; IV.2.4 Aspectos sociales; IV.3 Cambio climático; IV.4 Capacidad de carga del SAR; IV.5 Diagnóstico ambiental (incluye tendencias de deterioro, proyección a corto, mediano y largo plazo e índice de vulnerabilidad).

**Cap. V** ("Identificación, descripción y evaluación de los impactos ambientales, acumulativos y residuales, del sistema ambiental regional"):
V.1 Identificación de impactos; V.1.1 Metodología; V.2 Caracterización; V.2.1 Indicadores de impacto y de cambio climático; V.3 Valoración; V.4 Impactos residuales; **V.5 Impactos acumulativos y sinérgicos (nuevo)**; **V.6 Conclusiones** (en estructura.json es V.5). Exige además identificar los proyectos federales ya autorizados dentro del SAR con SIGEIA.

### 3) Recomendación mínima
**Un archivo aparte: `estructura_regional.json`** (copia de `estructura.json` con `"modalidad": "regional"`). Una bandera por subapartado no alcanza: la regional cambia ids, orden y títulos en los caps. II, IV y V, y la regla M01 valida ids en orden. Los caps. I, III, VI, VII y VIII se copian con cambios solo de título y de fundamento (REIA art. 13 en lugar de art. 12). El generador ya lee `estructura.json` por ruta fija (`generador.py:26`); habría que elegir el archivo según `modalidad`.

Ids a **agregar**:
- II.1.2 Criterios de selección del sitio del proyecto (cambia de II.1.1)
- II.1.4 Urbanización del área y descripción de servicios requeridos
- II.2 Características particulares del proyecto (encabezado)
- II.2.10 Otros proyectos
- IV.2 Caracterización y análisis del Sistema Ambiental Regional (encabezado)
- V.5 Impactos acumulativos y sinérgicos
- V.6 Conclusiones

Ids a **renumerar o retitular** en la regional:
- cap. II completo según la lista anterior (II.1.1 a II.1.4, II.2 a II.2.10);
- IV.1 "Delimitación del Sistema Ambiental Regional (SAR)";
- IV.4 "Capacidad de carga del SAR";
- V.4 se mantiene, V.5 pasa a Conclusiones (ahora V.6);
- retitular los caps. IV, V, VI, VII, VIII y II según los títulos oficiales de arriba.

Ids que **no se usan** en la regional: II.5.1, II.5.2, II.5.3, II.6, II.7, II.8.x, II.9 y II.9.1 (se reubican bajo II.2.x).

### Verificación de citas (solo las usadas aquí)
| F# | Ubicación | ¿Existe? | ¿Coincide? | Nota |
|---|---|---|---|---|
| Guía regional (F11 fundamentos) | PDF file/1059321, pp. 1-72 | Sí | Sí | Fecha solo por metadatos |
| REIA | arts. 10, 11, 12, 13 (pp. 12-13 del PDF) | Sí | Sí | Última reforma DOF 31-10-2014 |
| pipeline_MIA.md F5 | file/789437 | No abierto | n/d | POR CONFIRMAR; reemplazar por F11 |
Citas revisadas: 3, fallidas: 1 (F5 desactualizada, P2, sin impacto en ingreso).

### Hallazgos
- → **[P0]** No existe estructura regional; una MIA regional generada con `estructura.json` omitiría SAR, impactos acumulativos y sinérgicos y "otros proyectos", y tendría el cap. II numerado distinto al oficial — evidencia: guía regional pp. 9-19, 27-52; REIA art. 13 — corrección: crear `estructura_regional.json` con la lista de arriba y bloquear `modalidad: regional` hasta entonces.
- → **[P2]** `pipeline_MIA.md` F5 apunta a URL distinta y sigue POR CONFIRMAR — corrección: sustituir por file/1059321.
- → **[P2]** `pipeline_MIA.md` dice "contenido regional" sin mencionar SIGEIA ni la regla de que los radios de riesgo no sirven como SAR (guía p. 28 y p. 44) — corrección: agregar ambas como gates.
- → **[P3]** Los títulos de cap. VIII en `estructura.json` usan el texto del art. 13 fr. VIII ("resultados de la MIA"); el art. 12 fr. VIII dice "información señalada en las fracciones anteriores". No pude verificar cuál usa la guía 014 particular; no lo traté como falla.

### Pre-mortem (5 escenarios de prevención)
1. SAR delimitado con radios de riesgo o por municipios: la guía lo prohíbe expresamente.
2. Falta V.5 de impactos acumulativos o no se identifican proyectos federales previos en el SAR (SIGEIA).
3. Cap. II con numeración particular y sin criterios sinérgicos ni "otros proyectos".
4. Cap. VI redactado como "medidas" y no como "estrategias" (art. 13 fr. VI).
5. Homoclave equivocada: regional con riesgo es 015-B y sin riesgo 024; ya está en G0 del pipeline.

### POR CONFIRMAR pendientes
- Fecha de publicación en la página de gob.mx de la guía regional.
- Fichas CONAMER de 015-B y 024 (ya listadas en `fundamentos.md`).

### Preguntas abiertas
- ¿La ASEA acepta el índice regional con la numeración de la guía, o la ventanilla valida solo por contenido? No encontré evidencia.
- No revisé `indice.md` individualmente más allá de la búsqueda por "regional".

### Recomendación
PEDIR CAMBIOS — crear `estructura_regional.json` aparte con los ids anteriores y auditarlo contra esta guía antes de generar cualquier MIA regional.

---

## Verificación de implementación (2026-12-10)

Alcance: `omega/omega/mia/estructura_regional.json` (v2.0) contra la Guía 015 (PDF file/1059321, 72 pp., abierto y leído completo por mí hoy) y REIA art. 13 (PDF diputados.gob.mx, pp. 12-13, abierto hoy). Independencia: no escribí ese JSON.

### Veredicto
**Estado:** FALLA
**Confianza:** alta
**Bloqueadores (P0/P1 abiertos):** 2 (P1 x2). El P0 del estudio previo (no existe estructura regional) queda **cerrado**: el archivo existe, `cargar_estructura("regional")` lo lee (`generador.py:28-32`) y `test_mia.py:145` cubre ids y orden.

### Requisitos de admisión (ids, títulos, orden)
| # | Requisito | Estado | Evidencia |
|---|-----------|--------|-----------|
| 1 | Caps. I-VIII con título oficial; fundamento REIA art. 13 fr. I-VIII | VERIFICADO | Los 8 títulos coinciden palabra por palabra con REIA art. 13 (p. 13 del PDF) y con los encabezados de la guía (pp. 4, 9, 21, 27, 44, 54, 60, 63). Fracciones I-VIII en el orden correcto. |
| 2 | Cap. I: I.1.1-I.1.5, I.2.1-I.2.5 (+I.2.1.1), I.3.1-I.3.5 | VERIFICADO | Guía pp. 4-7: mismos ids, títulos y orden. |
| 3 | Cap. II: II.1, II.1.1-II.1.4, II.2, II.2.1-II.2.10 | VERIFICADO | Guía pp. 9-19: 18 ids, títulos y orden iguales; Tablas 3, 5-7, 8-9, 10-12 correctas. |
| 4 | Cap. III: apartados a) a k) | PARCIAL | La guía (pp. 21-25) usa letras, no III.1-III.11. El mapeo a-k es correcto y en orden (a=III.1 ... k=III.11), pero los fundamentos citan "III.5", ubicación que no existe en la guía (ver P2-1). |
| 5 | Cap. IV: IV.1, IV.1.1, IV.2, IV.2.1-IV.2.4, IV.3-IV.5 | VERIFICADO | Guía pp. 28-42: ids, títulos y orden iguales. |
| 6 | Cap. V: V.1, V.1.1, V.2, V.2.1, V.3-V.6 | VERIFICADO | Guía pp. 44-52. V.5 se titula "Impactos acumulativos" (p. 51) y V.6 "Conclusiones" (p. 52). |
| 7 | Cap. VI: VI.1-VI.5 | VERIFICADO | Guía pp. 54-58. |
| 8 | Cap. VII: VII.1-VII.5 | VERIFICADO | Guía pp. 60-61. |
| 9 | Cap. VIII: VIII.1.1-VIII.1.7, VIII.2 (VIII.3 omitido) | VERIFICADO | Guía pp. 63-66. VIII.3 es bibliografía recomendada; omitirla está declarado en `guia`. `VIII.1.1.VP` y `VIII.1.5.e` son ids propios del generador y cada uno cita su ubicación real (p. 63-65 y p. 66 inciso e). |
| 10 | Clasificación de fuente (expediente / capa oficial / HITL) | PARCIAL | Ver P1-2, P2-2 y P2-3. El resto es coherente: datos duros en expediente, juicio técnico en HITL. |
| 11 | Apartados de juicio técnico = HITL | PARCIAL | Todo el cap. VI-VII, IV.1-IV.5 salvo IV.2.4, II.1.2-II.2.8 y III.1-III.4, III.6, III.9-III.11 son HITL. Falla IV.2.4. |
| 12 | Cada fundamento con [F#] presente en la tabla de fuentes | FALTANTE | Ver P1-1. |

### Verificación de citas
| F# | Ubicación declarada | ¿Existe? | ¿Números, plazos y negaciones coinciden? | Nota |
|---|---|---|---|---|
| F2 REIA art. 13 fr. I-VIII | pp. 12-13 PDF Diputados (últ. ref. DOF 31-10-2014) | Sí | Sí | Abierto hoy. Coincide con los 8 títulos. |
| F2 REIA art. 36 (I.3.5) | guía p. 7, nota 8 | Sí | Sí | La guía lo remite al art. 36; no abrí el art. 36 en el REIA. |
| F1 LGEEPA art. 35 Bis 1 (I.3.5) | guía p. 3 ("35 Bis I") | Sí | Sí (por la guía) | No abrí LGEEPA hoy. |
| F1 LGEEPA art. 35 párr. 2 (III.5, III.6, III.8) | LGEEPA | No abierto | n/d | **No verificable desde la sesión**; PARCIAL. Se hereda de `estructura.json` particular. |
| **[F11] Guía 015** (todos los subapartados) | pipeline_MIA.md tabla de fuentes | **No** | n/d | En esa tabla F11 = "Acuerdo de simplificación ASEA (licencias de estaciones, LAU...), no toca MIA" (línea 181). La Guía 015 es F5 (URL vieja, POR CONFIRMAR, línea 175). `fundamentos.md` sí tiene F11 = guías ASEA, pero es otra tabla. |
Citas revisadas: 5 grupos (todas las fracciones del art. 13 y los 8 títulos); fallidas: 1 (F11), no verificable: 1 (LGEEPA 35 párr. 2).

### Hallazgos
- → **[P1-1]** `[F11]` en los 81 subapartados apunta, según la tabla de fuentes de `pipeline_MIA.md`, a un acuerdo de simplificación que no toca la MIA; la Guía 015 figura como F5 con URL vieja y POR CONFIRMAR — evidencia: `estructura_regional.json` (todos los `fundamento`) vs `pipeline_MIA.md:175,181` — corrección: (a) en `pipeline_MIA.md` fila F5, poner URL `.../file/1059321/015_GU_A_MIA_SH_REGIONAL.pdf`, fecha "18-11-2025 (metadatos del PDF)" y quitar POR CONFIRMAR; (b) reemplazar `[F11]` por `[F5]` en todos los fundamentos de `estructura_regional.json` y en el texto de `guia`. (Alternativa: aceptar F11 solo si el documento generado lleva la tabla de `fundamentos.md`; hoy no la lleva.)
- → **[P1-2]** `IV.2.4 Aspectos sociales` está como `"capa oficial"` con `campos_expediente: []`; la guía (pp. 39-41) exige factores socioculturales, nivel de aceptación, valor de sitios, patrimonio histórico y comunidades indígenas, que son levantamiento de campo y juicio del especialista, no una capa — corrección: `"fuente": "HITL"` (se conserva `responsable: especialista_campo`). Si se quiere una capa INEGI/CONAPO para demografía, declararla como apoyo dentro del HITL, no como fuente.
- → **[P2-1]** Fundamentos de cap. III citan "III.1 ... III.11", ubicaciones que no existen en la guía (usa a)-k)) — corrección: escribir "cap. III inciso e)" etc. en cada fundamento (III.1=a ... III.11=k); mantener los ids III.n para el orden (M01).
- → **[P2-2]** `V.1` (identificación de impactos, Leopold) está como `expediente` con `pendiente` de valoración. La identificación causa-efecto es juicio técnico (guía pp. 44-46) — corrección: dejar `expediente` solo si el generador marca el bloque `leopold` como borrador HITL obligatorio; si no, pasar a `HITL`. Verificar en `generador.py` bloque "leopold".
- → **[P2-3]** `II.2`, `II.2.9`, `I.1.4` y `VIII.1.1` son `expediente` con `pendiente`: aceptable porque el campo `pendiente` declara qué falta, pero ningún documento que ingrese puede conservar ese pendiente sin resolver — corrección: confirmar que `Reporte_HITL.md` bloquea el ingreso mientras exista algún `pendiente`.
- → **[P3-1]** `I.1.2 Naturaleza` toma `proyecto.tipo_instalacion`, pero la guía (p. 4) pide el inciso a)-f) del art. 3 fr. XI de la Ley ASEA y la Tabla 1 (hidrocarburos / petrolíferos / petroquímicos) — corrección: verificar que el mapeo de `tipo_instalacion` produce el inciso.
- → **[P3-2]** El estudio previo de este mismo reporte dijo "V.5 Impactos acumulativos y sinérgicos"; la guía (p. 51) dice solo "Impactos acumulativos". El JSON está bien; el error es del estudio previo.

### Lo que está sólido
- 8 capítulos, 80 subapartados y orden: iguales al texto oficial; sin ids faltantes ni sobrantes frente a la guía.
- Capa oficial correcta en III.5, III.7, III.8; III.6 (PDU) y III.9 HITL, coherente con "documento municipal".
- Todo cap. V (salvo V.1), VI y VII, y IV.1-IV.5, son HITL con responsable. Los cap. IV.1 y IV.1.1 incluyen la prohibición de radios de riesgo (guía p. 28).

### Pre-mortem (5 escenarios de prevención)
1. "Fundamentos sin fuente identificable": F11 apunta a un acuerdo ajeno a la MIA (P1-1).
2. "Aspectos sociales sin trabajo de campo ni aceptación comunitaria" generado desde una capa (P1-2).
3. SAR por radios de riesgo o límites municipales: cubierto (IV.1, p. 28).
4. Leopold generado sin valoración humana: cubierto solo si P2-2 se confirma.
5. Cap. III con citas a "III.5" que el evaluador no halla en la guía (P2-1).

### POR CONFIRMAR pendientes
- `pipeline_MIA.md` F5 sigue POR CONFIRMAR (P1-1).
- LGEEPA art. 35 párr. 2: no verificado hoy.
- No ejecuté `pytest` (sin acceso a shell); la cobertura de `test_mia.py:145` la leí, no la corrí.

### Preguntas abiertas
- ¿La ventanilla valida la numeración III.n o solo el contenido? Sin evidencia.

### Recomendación
PEDIR CAMBIOS — corregir P1-1 (F11 por F5 y completar la fila F5) y P1-2 (IV.2.4 a HITL); con eso y los P2, el índice, títulos y orden ya coinciden con la Guía 015.
