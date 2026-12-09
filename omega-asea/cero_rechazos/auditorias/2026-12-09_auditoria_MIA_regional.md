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
