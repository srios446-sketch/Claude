## Reporte de auditoría · MIA-P (2.ª vuelta), ARSH/ERA y PPA

**Fecha:** 09-12-2026 · **Auditor:** independiente (no redactó los archivos auditados)
**Alcance y estándar:**
- **MIA:** `omega/omega/mia/estructura.json` v2.0 contra la Guía 014 MIA-P (ASEA), https://www.gob.mx/cms/uploads/attachment/file/1059319/014_GU_A_MIA_SH_PARTICULAR.pdf. Usé la copia oficial ya descargada (`scratchpad/descargas/oficiales/014_GU_A_MIA_SH_PARTICULAR.txt`). Reporte previo: `2026-12-09_reauditoria_H1_y_estructura_MIA.md`.
- **ARSH:** `omega/omega/arsh/generador.py` (capítulos 1-10) y `escalas.json`, contra la *Guía para la elaboración del Análisis de Riesgo para el Sector Hidrocarburos*, portada "JULIO DE 2020" (002_GU_A_ARSH.txt l.15). La enlaza la página oficial de Guías ASEA: https://www.gob.mx/cms/uploads/attachment/file/1059308/002_GU_A_ARSH.pdf (guias.html l.348). Especificación interna: `omega-asea/03_pipelines/pipeline_ARSH.md`.
- **PPA:** `generador.py` (`PPA_SECCIONES`, `generar_ppa`) contra la *Guía para la elaboración del Programa para la Prevención de Accidentes del Sector Hidrocarburos*, https://www.gob.mx/cms/uploads/attachment/file/1059317/011_GU_A_PPA_SH.pdf (guias.html l.357). Copia: `011_GU_A_PPA_SH.txt`.
- Las tres guías dicen "se recomienda" y no son normativas. Lo exigible está en REIA art. 12 (MIA), LGEEPA art. 147 y el trámite ASEA-00-030 (PPA). Aun así, la ASEA evalúa con base en ellas.

**Pre-compromiso (causas probables de prevención):**
1. MIA: apartados del índice oficial que faltan o están mal numerados.
2. ARSH: jerarquización sin tablas de frecuencia y consecuencia con fuente, y sin matriz por receptor (5.4.1.4).
3. ARSH: descripción del proyecto o del proceso sin las tablas que pide la guía (Tablas 1, 2 y 16).
4. PPA: estructura que no sigue los numerales 5-17 de la guía, sobre todo el Plan de Atención a Emergencias (14).
5. Que llegue al ingreso texto interno: POR CONFIRMAR o rutas de archivo.

---

## Reporte de auditoría
### Veredicto
| Parte | Estado | Confianza | Bloqueadores P0/P1 |
|---|---|---|---|
| **1. MIA `estructura.json`** | **PASA** | alta | 0 |
| **2a. ARSH/ERA (`generador.py` + `escalas.json`)** | **FALLA** | alta | 3 (P1) |
| **2b. PPA (`generador.py`)** | **FALLA** | alta | 2 (P1) |

### 1. MIA: cierre de la FALLA B
| Punto del reporte previo | Estado | Evidencia |
|---|---|---|
| B-1: faltaban unos 27 subapartados | **CERRADO** | Todos los encabezados de la guía (grep de l.97-3829) tienen un id equivalente en el JSON: I.1.1-I.3.5 (16), II.1.1-II.9.1 (17), III.1-III.11 (11), IV.1-IV.5 (9), V.1-V.5 (7), VI.1-VI.5 (5), VII.1-VII.5 (5), VIII.1.1-VIII.2 (10). Los únicos que no tienen id propio son los encabezados agrupadores (I.1, I.2, I.3, II.1, II.8, IV.2, VIII.1) y VIII.3 |
| B-2: numeración propia y POR CONFIRMAR | **CERRADO** | Los ids usan la numeración de la guía. `guia` (l.4) cita file/1059319, registra el salto de II.1 a II.5 y la Tabla 5 repetida. No queda ningún POR CONFIRMAR |
| B-3: VIII.5 citaba VIII.1.4 | **CERRADO** | VIII.1.4 = Videos (guía l.3766) y VIII.1.5 = Memorias (l.3773) |
| B-4: clasificación y HITL | **CERRADO** | II.8.x, III.6 PDU, IV.1, IV.1.1, VIII.1.1 y VIII.1.2 llevan `responsable` (HITL). `generador.py:270` marca "expediente + HITL" y `_hitl` exige `pendiente` en las fuentes de expediente: los 6 casos lo tienen. III.5, III.7 y III.8 son "capa oficial" con un responsable jurídico (`_hitl` l.83-84: "cruce con capa oficial … y vinculación") |
| B-5: ambigüedad de la Tabla 5 | **CERRADO** | I.1.5 = "Tabla 5 de síntesis" (l.214); II.5.1 = "Tabla 5, Cónica Conforme de Lambert" (l.789); I.1.4 Tabla 3 (l.180), II.5.2 Tabla 8 (l.870), VI.4 Tabla 2 (l.3339). Todas coinciden |
| B-6: "Regulado" vs "promovente" | **CERRADO** | El título del cap. I usa "Regulado", igual que la guía (l.94) |

**Decisiones del constructor:**
- → **Omitir VIII.3 "Bibliografía recomendada (por tema)": CORRECTO.** En la guía l.3833 ss. es una lista de referencias para quien elabora la MIA (Arriaga 2000, Ceballos 2005, Challenger 1998…), no contenido que el Regulado entregue. Lo exigible es **VIII.1.7 "Bibliografía consultada"** (l.3823-3826), y el JSON lo incluye.
- → **Títulos del REIA en los caps. VI y VII: CORRECTO.** No hay conflicto, porque la guía usa los mismos títulos: VI "Medidas preventivas y de mitigación de los impactos ambientales" (l.3132) y VII "Pronósticos ambientales, y en su caso, evaluación de alternativas" (l.3471; el JSON solo omite la coma). El título del VIII en el JSON es el de la guía abreviado (l.3626-3627 "…los resultados de la manifestación de impacto ambiental").

**Residuales MIA (no bloquean):**
- → **[P3]** Los ids `VIII.1.1.VP` y `VIII.1.5.e` no existen como numerales en la guía: la versión pública es una viñeta de VIII.1.1 (l.3640-3641) y el laboratorio es un inciso de VIII.1.5. En el índice del docx conviene mostrarlos como "VIII.1.1 (versión pública)" y "VIII.1.5 e)".
- → **[P3]** III.7 (zonas de restauración) aparece como "capa oficial", pero no hay una capa federal uniforme. Ya tiene responsable jurídico, así que el riesgo es bajo.

### 2a. ARSH: requisitos (índice de la guía, 002_GU_A_ARSH.txt l.28-73)
| # | Apartado de la guía | Estado | Evidencia (generador.py) |
|---|---|---|---|
| 1 | 5.1 Descripción del proyecto (l.443-508) | **PARCIAL · P1** | Cap. 1 (l.100-105) solo imprime nombre, etapa, tipo, dirección y responsable técnico, **sin sección HITL**. Faltan las coordenadas geográficas/UTM (l.448-449), la fecha de inicio de operación (l.445-446), los criterios de diseño ante fenómenos naturales (l.451-456), los accesos (l.458), las actividades de terceros (l.463-466) y las **Tablas 1 y 2 de equipos** con TAG, capacidad, códigos, materiales, presión de prueba, condiciones de operación y diseño, y sistemas de seguridad (l.490-508). Para ductos, pozos y transporte no hay activación condicional de 5.1.2-5.1.4 |
| 2 | 5.2 Descripción del proceso (l.992-1024) | **PARCIAL · P1** | Cap. 2 (l.106-110) solo tiene tablas de sustancias, equipos y nodos, **sin HITL**. Falta la descripción del proceso por líneas, la filosofía de operación y los diagramas de bloques (l.994-997). Falta la **Tabla 16**, que pide CRETI, flujo, concentración, capacidad máxima, almacenamiento y cantidad de reporte del Listado (l.1003-1014). Faltan las **HDS conforme a NOM-018-STPS-2015** (l.1020-1024) |
| 3 | 5.3 Descripción del entorno | VERIFICADO | Cap. 3: meteorología + HITL de la serie de 10 años y del atlas |
| 4 | 5.4.1.1-5.4.1.3 Análisis preliminar, antecedentes, HAZOP | VERIFICADO | Tabla HAZOP + HITL "5.4.1.1, 5.4.1.2" (l.116-123) |
| 5 | 5.4.1.4 Jerarquización (l.1531-1748) | **FALTANTE · P1** | Ver H-A3 |
| 6 | 5.4.2.1 Frecuencias | VERIFICADO | Es HITL (l.123) |
| 7 | 5.4.2.2 Consecuencias | VERIFICADO | Tabla de escenarios + radios con criterio de la Tabla 31 |
| 8 | 5.5 Planos de radios | VERIFICADO | KML/SHP + HITL de escala 1:50,000-1:500, doble carta y 3 firmas (l.1961 de la guía) |
| 9 | 5.6 Vulnerabilidad e interacciones | VERIFICADO (P3) | Interacciones + HITL de efecto dominó; no separa 5.6.1 y 5.6.2 |
| 10 | 5.7 Reposicionamiento | VERIFICADO | HITL |
| 11 | 5.8 Sistemas de seguridad y medidas | **PARCIAL · P2** | Una sola tabla de recomendaciones. La guía pide tres subapartados: 5.8.1 sistemas, 5.8.2 medidas preventivas y 5.8.3 recomendaciones técnico-operativas (l.2196, 2224, 2237) |
| 12 | 5.9 Conclusiones / 5.10 Resumen ejecutivo | VERIFICADO | HITL |
| 13 | 6. LOPA (l.2316) | **FALTANTE · P2** | El generador no lo menciona; pipeline_ARSH R16 sí lo hace (condicional) |

**¿La guía fija una matriz o escalas?** **No.** 5.4.1.4 dice que los valores de frecuencia (probabilidad) y consecuencia (severidad) se definen con "bases de datos propios (preferentemente) o de bibliografía especializada… justificando la información… y/o indicando las fuentes" (l.1533-1537). Las **Tablas 27 y 28 son formatos vacíos**: "deben ser establecidas por los Regulados, considerando que sean consistentes con los criterios de tolerabilidad de Riesgo" (l.1558-1559, 1584-1585). El tamaño es libre: "si la matriz es 6x6 deben existir 6 clasificaciones" (l.1560-1561), así que **5x5 es válido**. Lo que **sí fija**:
- → la **consecuencia por receptor**: personas, población, medio ambiente, instalación, producción y otro (Tabla 28, l.1576);
- → la frecuencia **considerando** las salvaguardas (l.1566-1570) y la consecuencia **sin** las medidas activas (l.1592-1597);
- → **matrices por cada receptor** (l.1599-1601, Figs. 2-5);
- → las regiones **A No tolerable / B ALARP / C Tolerable** (Fig. 6, l.1710-1717);
- → la **Tabla 29**, con los escenarios ordenados de mayor a menor riesgo y su región (l.1721-1738);
- → para los escenarios en A, desarrollar 5.4.2.1 y 5.4.2.2 (l.1743-1744).

### 2b. PPA: índice real de la Guía 011 (011_GU_A_PPA_SH.txt l.11-32)
Introducción · 1 Objetivo · 2 Campo de aplicación · 3 Términos · 4 Generalidades · **5 Datos Generales** (5.1 Regulado fr. I-VII; 5.2 Instalación fr. I-VII) · **6 Descripción del entorno** de la instalación con actividades altamente riesgosas · **7 Descripción de las instalaciones** · **8 Procesos productivos y sustancias peligrosas** · **9 Escenarios identificados en el ERA** · **10 Zonas vulnerables** · **11 Sistemas de seguridad** · **12 Medidas preventivas** (12.2-12.3: programas de inspección y mantenimiento, capacitación y simulacros) · **13 Programa de actividades derivadas de las recomendaciones del ERA** (Tabla 6, Plan de Acción) · **14 Plan de Atención a Emergencias** (14.1 PAEI: organigrama, directorio (Tabla 7), equipos, rutas, procedimientos; 14.2 PAEE: grupos de apoyo (Tabla 8), recursos, rutas, procedimientos) · **15 Plan para atender liberaciones de sustancias peligrosas** · **16 Comunicación externa** · **17 Listado de instrumentos normativos** · Anexo A (plano del entorno y escenarios) · Referencias. El contenido del documento corresponde a los numerales 5-17. La guía cita la LSH (DOF 18-03-2025), así que es una edición de 2025 o posterior (l.928). Se refiere al trámite ASEA-00-030 (l.160).

| # | Numeral de la guía | Sección O.M.E.G.A. | Estado |
|---|---|---|---|
| 5 | Datos Generales (l.210-279) | 1 Datos generales | **PARCIAL · P1**: solo RFC, representante legal y domicilio. Faltan CURR, **n.º de autorización del SASISOPA**, actividad y n.º de permiso (5.1 fr. III, IV, VII, l.221-227), fecha de inicio de operaciones, ubicación en mapa, motivo (inicial o actualización), trabajadores por turno, **oficio de la autorización de impacto y riesgo** y **oficio de observaciones al ERA** (5.2 fr. II-VII, l.235-279) |
| 6 | Entorno | — | **FALTANTE** |
| 7 | Descripción de las instalaciones | — | **FALTANTE** |
| 8 | Procesos y sustancias peligrosas (HDS) | — | **FALTANTE** |
| 9 | Escenarios del ERA | 2 Escenarios y radios | PARCIAL: hay radios, pero no el catálogo ordenado (9.1, l.487) |
| 10 | Zonas vulnerables | — | **FALTANTE** (el ARSH ya calcula interacciones que podrían reutilizarse) |
| 11 | Sistemas de seguridad | — | **FALTANTE** |
| 12 | Medidas preventivas | 3 Medidas + 6 Capacitación y simulacros + 7 Mantenimiento | PARCIAL, repartido en tres secciones |
| 13 | Programa de actividades (Tabla 6) | — | **FALTANTE**: la sección 3 lista las recomendaciones del HAZOP, pero sin responsable, tipo P/C/M ni fechas |
| 14 | Plan de Atención a Emergencias | 4 Brigadas + 5 Directorio | PARCIAL: falta la estructura PAEI/PAEE, los equipos, las rutas y los procedimientos |
| 15 | Liberaciones de sustancias peligrosas | — | **FALTANTE** |
| 16 | Comunicación externa | — | **FALTANTE** |
| 17 | Instrumentos normativos | — | **FALTANTE** |
| — | (no existe en la guía) | 8 Firmas | **SOBRA** como sección. Las firmas que pide la guía van en los planos (14.1.3, 14.1.4, 14.2.2, 14.2.3: "nombre de quién lo elaboró, revisó y autorizó") |

### Verificación de citas
| Cita | Ubicación | ¿Existe? | ¿Coincide? | Nota |
|---|---|---|---|---|
| Guía 014: índice completo | 014.txt l.97-3833 | Sí | Sí | Los 80 ids del JSON cuadran |
| Guía 014: títulos de los caps. VI, VII y VIII | l.3132, 3471, 3626 | Sí | Sí | — |
| Guía 014: Tablas 2, 3, 5 y 8 | l.180, 214, 789, 870, 3339 | Sí | Sí | — |
| pipeline_ARSH F15: "rev. 10-08-2020", file/569599 | 002.txt l.15; guias.html l.348 | Sí | **No exacto** | La portada dice "JULIO DE 2020" y la liga vigente en la página oficial es file/1059308 (P3) |
| pipeline_ARSH: "la matriz la define el regulado (p. ej. 6×6), regiones A/B/C" [F15 §5.4.1.4] | l.1558-1561, 1710-1717 | Sí | Sí | — |
| escalas.json: "la Guía ARSH 2020 (5.4.1.4) deja la matriz al regulado" | l.1558-1559 | Sí | Sí | Pero omite la obligación por receptor |
| Generador ARSH: "Meteorología (Guía ARSH 5.4.2.2)" | sección 5.4.2.2 | Sí | No re-verifiqué 1.5 m/s A-B/F | Lo verificó el pipeline (P2, muestreo) |
| Generador ARSH: plano 1:50,000 a 1:500, doble carta, firmas (5.5) | l.1950-1961 | Sí | Sí | — |
| Generador PPA: "contrastar numerales 4.1-4.5" | 011.txt l.151-207 | Existen | **No** | 4.1-4.6 son Generalidades; el contenido son los numerales 5-17 |
| Generador PPA: "la Guía PPA 011 no está en el repositorio" | guias.html l.357 | — | **Falso** | La guía existe y está publicada (file/1059317) |

Revisadas 10; fallidas 3.

### Hallazgos
**`omega/omega/mia/estructura.json`**
- Sólido. Solo quedan los dos P3 de arriba.

**`omega/omega/arsh/generador.py` (ARSH)**
- → **[P1] H-A1 El cap. 1 (5.1) se presenta como completo, pero está incompleto.** — evidencia: `generador.py:100-105` no tiene `_hitl`; guía l.445-508. — corrección: agregar coordenadas (`ubicacion.poligono_geo/utm`) y `fechas.inicio_operacion`, la Tabla 1/2 de equipos (con lo que el expediente tenga y el resto como falta) y `_hitl(doc, "5.1", "el proyectista", hitl, "Criterios de diseño ante fenómenos naturales, accesos, actividades de terceros, autorizaciones vigentes, anexo fotográfico; 5.1.2-5.1.4 si es ducto, pozo o transporte.")`.
- → **[P1] H-A2 El cap. 2 (5.2) no tiene la Tabla 16, las HDS ni HITL.** — evidencia: `generador.py:106-110`; guía l.994-1024. — corrección: cambiar la tabla de sustancias por las columnas de la Tabla 16 (nombre IUPAC, CAS, CRETI, flujo, concentración, capacidad de proceso y transporte, almacenamiento máximo en t, tipo de almacenamiento, cantidad de reporte del Listado) y agregar `_hitl(doc, "5.2", …, "Descripción del proceso, filosofía de operación, diagramas de bloques; HDS conforme a NOM-018-STPS-2015.")`.
- → **[P1] H-A3 La jerarquización (5.4.1.4) no está en el documento.** — evidencia: `generador.py:118-119` mete en el docx la ruta interna "omega/arsh/escalas.json" en lugar de las tablas. No hay Tablas 27 y 28, ni matrices por receptor, ni Tabla 29. La columna "Riesgo" muestra bajo/medio/alto, no la región A/B/C. Guía l.1533-1538, 1576, 1599-1601, 1721-1738. — corrección: (a) insertar las Tablas 27 y 28 desde `escalas.json` con rango/año, criterio y **fuente**; (b) una matriz por receptor (personal, población, medio ambiente, instalación/producción); (c) la Tabla 29 ordenada de mayor a menor con la región A/B/C (`esc["regiones"][nivel]`); (d) borrar la ruta interna del texto; (e) bloquear la generación mientras `escalas.json["estado"]` contenga "POR CONFIRMAR".
- → **[P2] H-A4** El cap. 8 no separa 5.8.1, 5.8.2 y 5.8.3 (l.2196-2237): agregar los tres subtítulos.
- → **[P2] H-A5** LOPA (§6, l.2316): agregar un HITL condicional "si la regulación aplicable lo exige (Anexo 6)".
- → **[P3] H-A6** Títulos abreviados. Cap. 5: "Representación en planos de los radios potenciales de afectación". Cap. 6: "Análisis de vulnerabilidad e interacciones de riesgo". Cap. 8: "Sistemas de seguridad y medidas para administrar los escenarios de riesgo" (l.52-57). Cap. 6: separar 5.6.1 y 5.6.2.

**`omega/omega/arsh/escalas.json`**
- → **[P1] (parte de H-A3)** La severidad es una sola escala genérica. La Tabla 28 (l.1574-1583) pide una clasificación **por receptor**. — corrección: cambiar `"severidad"` por un objeto por receptor (`personal`, `poblacion`, `ambiente`, `instalacion_produccion`) y agregar `"fuente"` a frecuencia y severidad. Una 5x5 es válida (l.1560-1561). Los POR CONFIRMAR actuales son correctos mientras sea configuración, pero no pueden llegar al documento.
- → **[P2] H-A7** `hazop.py:65` escribe "Regiones (POR CONFIRMAR)" en la hoja Matriz del xlsx, y ese xlsx es un anexo del expediente (pipeline_ARSH §4). — corrección: escribirlo solo si `estado` sigue pendiente y bloquear la exportación final en ese caso.

**`omega/omega/arsh/generador.py` (PPA)**
- → **[P1] H-P1 La estructura no sigue la guía.** — evidencia: `PPA_SECCIONES` (l.24-25) tiene 8 secciones; la guía tiene 13 numerales de contenido (5-17, l.18-30). — corrección: `PPA_SECCIONES = ["Datos Generales", "Descripción del entorno de la Instalación donde se realizan las Actividades Altamente Riesgosas", "Descripción de las Instalaciones", "Descripción de los procesos productivos y Sustancias Peligrosas", "Escenarios identificados en el Estudio de Riesgo Ambiental", "Zonas Vulnerables", "Sistemas de Seguridad", "Medidas preventivas", "Programa de actividades derivadas de las recomendaciones del Estudio de Riesgo Ambiental", "Plan de Atención a Emergencias", "Plan para atender los efectos de las liberaciones potenciales de Sustancias Peligrosas", "Comunicación externa", "Listado de instrumentos normativos"]` numeradas **5 a 17**. Mover Brigadas y Directorio a 14.1.1-14.1.2 / 14.2.1 (Tablas 7 y 8). Mover Capacitación, simulacros y mantenimiento a 12.2-12.3. Usar los radios en el 9 y las interacciones del ARSH en el 10. Construir el 13 como Tabla 6 (n.º, recomendación, actividad, responsable, nivel de riesgo, tipo P/C/M, fechas). Eliminar "Firmas" como sección y poner el cajetín elabora/revisa/autoriza en los planos del 14.
- → **[P1] H-P2 Los datos generales (5) están incompletos.** — evidencia: `generador.py:169-172`; guía l.215-279. — corrección: agregar los campos CURR, número de autorización SASISOPA, permiso, fecha de inicio de operaciones, motivo de presentación, trabajadores por turno, oficio de autorización de impacto y riesgo, y oficio de observaciones al ERA. Si no existen en `Expediente`, registrarlos como `faltas` y no inventarlos.
- → **[P2] H-P3** `generador.py:187` es una nota falsa: la guía sí está disponible y los numerales a contrastar no son 4.1-4.5. — corrección: "Estructura según la Guía PPA ASEA (file/1059317), numerales 5-17."

**`omega-asea/03_pipelines/pipeline_ARSH.md`**
- → **[P3]** F15: cambiar la URL a https://www.gob.mx/cms/uploads/attachment/file/1059308/002_GU_A_ARSH.pdf (la de la página oficial) y la fecha a "julio de 2020". FUND: la URL del PPA es correcta.
- **Integridad:** no encontré en los archivos instrucciones dirigidas al auditor.

### Pre-mortem (la ASEA previno el expediente)
1. **ERA de un ducto sin Tablas 1 y 2 ni trazo**: el cap. 1 no pide nada para ductos → H-A1.
2. **ARSH con una sola matriz genérica**: la ASEA pide las matrices por receptor y la fuente de las frecuencias → H-A3.
3. **ARSH que dice "ver omega/arsh/escalas.json"**: es una referencia a un archivo inexistente para la autoridad → H-A3 (d).
4. **PPA sin el n.º de oficio de observaciones al ERA ni la autorización del SASISOPA**: el PPA no se vincula con su ERA → H-P2.
5. **PPA sin PAEE, comunicación externa ni procedimientos de limpieza** → H-P1.
Ninguno de los cinco está cubierto hoy en los generadores.

### POR CONFIRMAR pendientes
- → `escalas.json`: rangos por año y criterios de severidad. Los define el Regulado (correcto como configuración); bloquear el ingreso mientras sigan pendientes.
- → Plazo de resolución del ASEA-00-030 (pipeline_ARSH POR CONFIRMAR 4). No lo investigué.

### Preguntas abiertas
- → ¿La ficha CNARTyS del ASEA-00-030 exige algo más que la guía 011? No la abrí; los requisitos del PPA se basan solo en la guía.
- → ¿La URL file/569599 sigue en línea? No la abrí. Usé la copia 1059308 que enlaza la página oficial; la portada es la misma ("JULIO DE 2020").

### Recomendación
**MIA: APROBAR** la estructura. **ARSH y PPA: PEDIR CAMBIOS.** Hay que cerrar H-A1 a H-A3 en `generador.py` y `escalas.json`, y H-P1 y H-P2 en `generar_ppa`, antes de generar cualquier documento para ingresar.

---

## Verificación final (re-auditoría de los 5 P1, 09-12-2026)

**Alcance:** solo H-A1, H-A2, H-A3, H-P1 y H-P2, más el fundamento de B08 (y A06, que el constructor creó para H-A3 e). Fuentes: copias oficiales `002_GU_A_ARSH.txt` y `011_GU_A_PPA_SH.txt` (file/1059308 y file/1059317), que volví a abrir en esta sesión. Leí el código; **no lo ejecuté**.

| P1 | Estado | Evidencia |
|---|---|---|
| H-A1 (5.1) | **CERRADO** | `generador.py:147-173`: fecha de inicio de operación, tabla de vértices WGS84, Tabla 1 (TAG, tipo, capacidad, sustancia, códigos/materiales/presión de prueba), Tabla 2 (P y T de diseño y operación) y `_hitl` 5.1 con fenómenos naturales, accesos, terceros y 5.1.2-5.1.4. Los campos existen en `expediente/modelo.py` |
| H-A2 (5.2) | **CERRADO** | `generador.py:174-187`: Tabla 16 con las 9 columnas, tabla de HDS (NOM-018-STPS-2015) y `_hitl` 5.2 con proceso, filosofía de operación y diagramas |
| H-A3 (5.4.1.4) a-d | **CERRADO** | `_tablas_27_28` (l.44-50) con fuente; `escalas.json` tiene severidad por los 4 receptores y `fuentes`; `_matrices_y_tabla_29` (l.53-72) da una matriz por receptor con región y la Tabla 29 ordenada con región A/B/C; la ruta interna ya solo va al Reporte_HITL (l.231). A06 cita bien 5.4.1.4 (guía l.1533-1538: "indicando las fuentes o referencias bibliográficas") |
| H-A3 (e) bloqueo | **ABIERTO · P1** | Ver H-A8 |
| H-P1 (estructura 5-17) | **CERRADO** | `generar_ppa` (l.265-363) tiene los numerales 5 a 17 con los títulos de la guía, PAEI 14.1 y PAEE 14.2, Tabla 6 en el 13 y Tablas 1, 2, 3 y 5. Ya no existe la sección "Firmas" |
| H-P2 (datos generales) | **CERRADO** | Tablas 5.1 fr. I-VII y 5.2 fr. I-VII (l.267-286) coinciden una a una con la guía l.217-280. La fr. IV de 5.2 (motivo) va como falta porque `Expediente` no tiene el campo; así lo pedía la corrección |

**Hallazgo nuevo**
- → **[P1] H-A8 El generador ARSH disfraza el marcador POR CONFIRMAR.** — evidencia: `generador.py:29-30` `_t()` cambia "POR CONFIRMAR" por "PENDIENTE DE CONFIRMAR", así que la verificación `PROHIBIDOS` de `_cerrar` (l.115) ya no lo detecta. A06 (`hazop.pendiente`) solo revisa `esc["fuentes"]` y no los rangos (`frecuencia`) ni los criterios (`severidad.*.niveles`), que hoy dicen "POR CONFIRMAR rango /año" y "POR CONFIRMAR criterio". Si alguien llena las fuentes y deja los rangos, A06 pasa y el ARSH sale con "Muy improbable (PENDIENTE DE CONFIRMAR rango /año)" en las Tablas 27 y 28. Es un documento para ingresar con un pendiente (regla 4). — corrección: borrar `_t` y usar el texto tal cual, para que PROHIBIDOS lo bloquee; o que `pendiente()` revise también `frecuencia`, `severidad` y `estado`. Agregar una prueba con fuentes llenas y rangos pendientes que debe fallar.

**B08: fundamento**
- → **VERIFICADO.** La guía 011 numeral 9.1 (l.487-495) habla de "una tabla con el catálogo de escenarios de riesgo… clave de escenario, descripción… radios potenciales de afectación", y 10.1 (l.578-583) remite a "los escenarios a que se hace referencia en el numeral 9.1". La cita de B08 es fiel.
- → **[P3]** 9.1 dice "**podrá** generar"; el P1 de B08 es una decisión interna, no una obligación textual. 9.1 pide además que los escenarios vayan "ordenados de mayor a menor riesgo", y la tabla del numeral 9 (l.318-319) sigue el orden de `exp.escenarios`: conviene ordenarla.
- → **[P3]** A la Tabla 3 del PPA le faltan los parámetros de fuga (tamaño, tasa, inventario, tiempo, P y T; guía l.525-532). Está cubierto por HITL "Parámetros de la simulación" (l.322).

### Veredicto final por instrumento
| Instrumento | Estado | Confianza | Bloqueadores P0/P1 |
|---|---|---|---|
| **ARSH/ERA** | **FALLA** | alta | 1 (H-A8) |
| **PPA** | **PASA** (estructura del generador) | media (no ejecutado) | 0 |

**Recomendación:** ARSH: **PEDIR CAMBIOS** (cerrar H-A8). PPA: **APROBAR** el generador. Cualquier PPA concreto sigue sujeto a que no lleve marcadores `[FALTA EN EXPEDIENTE…]` al ingresar.
