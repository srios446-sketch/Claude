# Pipeline MIA · Manifestación de Impacto Ambiental del Sector Hidrocarburos (ASEA)

> Subagente C · Pipeline · corte 9-dic-2026 · independiente de herramienta
> Regla: toda afirmación normativa lleva [F#]. Sin fuente = **POR CONFIRMAR**.
> Limitación de esta corrida: dof.gob.mx, gob.mx, catalogonacional.gob.mx y diputados.gob.mx **no se pudieron abrir directamente** (red de la sesión); las citas se tomaron de resultados de búsqueda que apuntan a esas URLs. Antes de producción, **abrir cada PDF y confirmar el artículo exacto**.

## TL;DR

- **La MIA del sector hidrocarburos se tramita ante la ASEA, no ante SEMARNAT** → homoclaves **ASEA-00-015-A** (particular sin actividad altamente riesgosa), **ASEA-00-015-C** (particular con actividad altamente riesgosa, lleva Estudio de Riesgo) y **ASEA-00-015-B** (regional) [F7][F8].
- **Plazo legal de resolución: 60 días**, ampliable hasta 60 más por complejidad; la solicitud de información adicional **suspende** el plazo [F1 art. 35 Bis][F2 art. 22].
- **Tres causales de negativa en la ley**: contravenir normas/NOM, afectar o poner en riesgo especies amenazadas/en peligro, y **falsedad de información** [F1 art. 35].
- **Ojo 2026**: la simplificación SEMARNAT del 1-abr-2026 (fusión 04-002-A/B, ventanilla electrónica) **es de SEMARNAT**; para ASEA no se confirmó un cambio equivalente en la MIA → **POR CONFIRMAR** [F14][F11].
- **Guía vigente**: ASEA publica "Guía para la presentación de la MIA del Sector Hidrocarburos, modalidad Particular" (archivo 014) → hay que **re-mapear los capítulos de O.M.E.G.A. contra esa guía** [F4][F6].
- **Lo que falta en O.M.E.G.A.**: módulo de vinculación jurídica (cap. III), línea base con fuentes oficiales, motor de checklist de admisibilidad, y control de firmas/pago/ingreso.

---

## 1. Entradas

### 1.1 Datos del promovente y del responsable técnico
| Campo | Tipo | Quién lo provee | Fundamento |
|---|---|---|---|
| Razón social, RFC, domicilio fiscal y para oír notificaciones, correo | texto / RFC validado | Cliente | [F2 art. 12 fr. I] |
| Acta constitutiva y poder del representante legal (notarial) | PDF | Cliente | [F3 art. 15, 19] |
| Identificación oficial del representante | PDF | Cliente | [F3 art. 15] |
| Responsable técnico del estudio: nombre, RFC, cédula profesional | texto + PDF | Sebastian / consultora | [F2 art. 12 fr. I][F2 art. 36] |
| Declaración bajo protesta de decir verdad del responsable técnico | documento firmado | Responsable técnico | [F2 art. 36][F1 art. 35 Bis 1] |
| Permiso/título habilitante del sector (CNE/SENER) si aplica | PDF | Cliente | **POR CONFIRMAR** (marco LSH 2025 [F26]) |

### 1.2 Datos del proyecto
| Campo | Tipo | Quién | Notas |
|---|---|---|---|
| Nombre, tipo de actividad del sector (expendio, almacenamiento, distribución, transporte por ducto, etc.) | catálogo | Cliente + Sebastian | Define modalidad y homoclave |
| Coordenadas del polígono (vértices) | UTM/geográficas, datum | Cliente / topógrafo | Formato y datum exigidos: **POR CONFIRMAR** en guía [F4] |
| Archivo geoespacial (KML/SHP) del predio, obras y áreas de influencia | KML / SHP | Sebastian (GIS) | **POR CONFIRMAR** formato exigido |
| Superficie total, de obras permanentes y temporales | m² (número) | Proyectista | [F2 art. 12 fr. II] |
| Etapas: preparación, construcción, operación-mantenimiento, abandono; cronograma | tabla | Proyectista | [F2 art. 12 fr. II] |
| Inventario de sustancias y cantidades máximas almacenadas | tabla (sustancia, CAS, kg/L) | Cliente | Compara contra **Listados de actividades altamente riesgosas** (DOF 1990 y 1992) → **POR CONFIRMAR** cita DOF exacta |
| Planos de arquitectura, ingeniería, instalaciones, diagramas de flujo | PDF/DWG | Proyectista | [F4] |
| Insumos, residuos (peligrosos, de manejo especial), emisiones, descargas | tabla | Proyectista | [F2 art. 12 fr. II] |
| Uso de suelo municipal / constancia de compatibilidad | PDF | Cliente / municipio | Práctica para cap. III → **POR CONFIRMAR** si es requisito ASEA |

### 1.3 Datos de línea base (sistema ambiental)
| Campo | Tipo | Fuente típica |
|---|---|---|
| Delimitación del Sistema Ambiental (SA) y área de influencia | polígono + justificación | Cuencas/microcuencas, ordenamiento |
| Clima, geología, edafología, hidrología superficial y subterránea | capas + texto | INEGI, CONAGUA, SMN (**citar fuente y fecha de capa**) |
| Vegetación y uso de suelo; flora y fauna (muestreo de campo) | listados + esfuerzo de muestreo | Trabajo de campo + NOM-059-SEMARNAT (vigencia **POR CONFIRMAR**) |
| Aspectos socioeconómicos, paisaje | tablas | INEGI censos |
| Instrumentos: POET, PDU, ANP, AICAS, RAMSAR, regiones prioritarias | capas + vinculación | SEMARNAT/CONANP |

### 1.4 Para MIA con actividad altamente riesgosa (ASEA-00-015-C)
- **Estudio de Riesgo Ambiental** (ver pipeline_ARSH.md, variante ERA) [F1 art. 30][F18].

### 1.5 Administrativos
- **Comprobante de pago de derechos** (e5cinco) conforme LFD art. 194-H; monto 2026 actualizado por RMF Anexo 4 → **monto POR CONFIRMAR** [F25].
- Formato de solicitud oficial ASEA (FF-ASEA vigente) → **número de formato POR CONFIRMAR** [F11].
- Resumen ejecutivo de la MIA (requisito clásico del REIA) [F2 art. 17] → confirmar si la guía ASEA vigente lo mantiene.

---

## 2. Pasos en orden (con metodologías)

| # | Paso | Detalle / metodología |
|---|---|---|
| P0 | **Determinar si aplica MIA y qué modalidad** | Supuestos de LGEEPA art. 28 y REIA art. 5 [F1][F2]. Particular vs. regional: REIA art. 11 (regional para parques industriales, proyectos que alteren cuencas, conjuntos de proyectos en una región, planes/programas) [F2]. ¿Hay actividad altamente riesgosa? → comparar inventario contra cantidades de reporte de los Listados → define 015-A vs 015-C. Alternativa: Informe Preventivo o exención (**POR CONFIRMAR** homoclaves ASEA). |
| P1 | **Recopilación de insumos** | Checklist de §1 con estado (recibido/validado/faltante). |
| P2 | **Cap. I Datos generales** | Proyecto, promovente, responsable técnico [F2 art. 12 fr. I]. |
| P3 | **Cap. II Descripción del proyecto** | Ubicación, superficies, etapas, obras asociadas, insumos, residuos, emisiones, programa de trabajo [F2 art. 12 fr. II]. Para ASEA, matriz etapa–actividad del sector (la guía trae una no limitativa) [F4]. |
| P4 | **Cap. III Vinculación con instrumentos jurídicos** | Artículo por artículo: LGEEPA, REIA, Ley ASEA, LSH 2025, NOM-ASEA aplicables, NOM-059, POET/PDU, ANP, convenios. Cada criterio del POET/UGA → cómo cumple el proyecto [F2 art. 12 fr. III]. |
| P5 | **Cap. IV Sistema ambiental y diagnóstico** | Delimitación del SA justificada, caracterización abiótica/biótica/socioeconómica, problemática ambiental detectada [F2 art. 12 fr. IV]. |
| P6 | **Cap. V Identificación y evaluación de impactos** | **Matriz de Leopold** (acción × factor, magnitud/importancia) como cribado, y **Conesa** (importancia I = ±(3IN+2EX+MO+PE+RV+SI+AC+EF+PR+MC)) para jerarquizar; impactos acumulativos, sinérgicos y residuales [F2 art. 12 fr. V]. La metodología la elige el consultor; debe **justificarse y ser reproducible** (cap. VIII) → método exigido por guía: **POR CONFIRMAR** [F4]. |
| P7 | **Cap. VI Medidas preventivas y de mitigación** | Una medida por cada impacto significativo; tipo (prevención, mitigación, compensación), etapa, indicador, meta, responsable, costo; **Programa de Vigilancia Ambiental** [F2 art. 12 fr. VI]. |
| P8 | **Cap. VII Pronósticos ambientales y alternativas** | Escenarios sin proyecto / con proyecto / con proyecto + medidas [F2 art. 12 fr. VII]. |
| P9 | **Cap. VIII Instrumentos metodológicos** | Planos, fotografías, memorias, bases de datos, bibliografía, anexos [F2 art. 12 fr. VIII]. |
| P10 | **ERA (solo 015-C)** | Ver pipeline_ARSH.md §2 variante ERA [F18]. |
| P11 | **Resumen ejecutivo** | [F2 art. 17] — confirmar vigencia en guía 2026. |
| P12 | **Integración del expediente** | Solicitud oficial, pago, poderes, protesta, archivos digitales; orden y foliado según guía [F4]. |
| P13 | **QA final "cero rechazo"** | Checklist de §3 + revisión cruzada contra causas_rechazo.md. |
| P14 | **Ingreso** | Ventanilla ASEA u **OPE 2.0** (Reglas DOF 3-jul-2025; uso optativo) [F13]. Confirmar que ASEA-00-015-x esté habilitado en OPE → **POR CONFIRMAR**. |
| P15 | **Seguimiento** | Integración del expediente, publicación en Gaceta ASEA [F31], posible consulta pública [F1 art. 34], atención de información adicional [F2 art. 22]. |
| P16 | **Post-resolución** | Cumplimiento de términos y condicionantes, informes, modificaciones (ASEA-00-039) [F9]. |

### Diferencias MIA **regional** (ASEA-00-015-B)
- **Cuándo**: supuestos de REIA art. 11 [F2]; guía propia ASEA [F5].
- **Contenido (REIA art. 13)** [F2]: el SA es **regional**; se exige identificar **impactos acumulativos y residuales del sistema ambiental regional**, describir la **problemática regional** y **escenarios** del sistema con y sin proyecto; vinculación con planes y programas regionales.
- **Proceso**: misma ley y plazos (art. 35 Bis), pero en la práctica mayor probabilidad de **ampliación de plazo** y de **consulta pública / reunión pública** → **POR CONFIRMAR** estadística.

---

## 3. Validaciones por paso (gates)

| Gate | Qué se revisa antes de avanzar | Bloquea si… |
|---|---|---|
| G0 (P0) | Modalidad y homoclave justificadas por escrito; inventario vs. Listados | No hay inventario de sustancias o la modalidad no tiene fundamento |
| G1 (P1) | 100 % de insumos con fuente y fecha; poderes vigentes; RFC válido | Falta poder notarial o identificación → prevención segura [F3 art. 17-A] |
| G2 (P3) | Coordenadas cierran el polígono; superficies suman; KML abre y coincide con planos | Diferencia > tolerancia definida (**definir**) |
| G3 (P4) | Cada instrumento aplicable listado con artículo y análisis; UGA identificada con capa oficial | Proyecto incompatible con POET/ANP → **riesgo de negativa** [F1 art. 35] |
| G4 (P5) | Delimitación del SA justificada; muestreo con esfuerzo y fechas; especies NOM-059 identificadas | Sin trabajo de campo o especies en riesgo sin medida |
| G5 (P6) | Matriz completa (sin celdas vacías), criterios explicados, trazabilidad acción→impacto | Impacto significativo sin medida |
| G6 (P7) | Cada impacto relevante ↔ ≥1 medida ↔ indicador ↔ responsable | Medida genérica "se cumplirá la normatividad" |
| G7 (P10) | ERA consistente con MIA (mismas sustancias, cantidades, coordenadas) | Inconsistencia entre documentos → posible "falsedad" o información adicional |
| G8 (P12) | Firmas autógrafas/FIEL según medio; protesta del responsable; pago con monto vigente; nombres idénticos en todos los documentos | Cualquier faltante |
| G9 (P13) | Consistencia transversal: mismo nombre de proyecto, superficie, coordenadas, sustancias en MIA, ERA, planos, KML, solicitud | Una sola discrepancia |

---

## 4. Salidas

### 4.1 Estructura de capítulos
- **Base legal (REIA art. 12, particular)** [F2]: I Datos generales · II Descripción del proyecto · III Vinculación con ordenamientos jurídicos · IV Sistema ambiental y problemática · V Identificación, descripción y evaluación de impactos · VI Medidas preventivas y de mitigación · VII Pronósticos y alternativas · VIII Instrumentos metodológicos y elementos técnicos.
- **Guía ASEA vigente (014_GU_A_MIA_SH_PARTICULAR)** [F4]: una consultora reporta **9 capítulos** en las guías ASEA [F29] → **lista exacta POR CONFIRMAR** abriendo el PDF.
- **Regional (REIA art. 13)** [F2][F5]: mismos bloques con enfoque regional, impactos acumulativos/residuales y escenarios.

### 4.2 Anexos y formatos
- Solicitud (formato FF-ASEA vigente) → **POR CONFIRMAR** número.
- Resumen ejecutivo [F2 art. 17].
- Planos firmados, memoria fotográfica, KML/SHP, matrices (xlsx), bases de datos de muestreo.
- ERA (solo 015-C) [F18].
- Pago de derechos LFD 194-H [F25].
- Poder notarial, identificación, protesta del responsable técnico [F2 art. 36].
- Número de tantos impresos/digitales → **POR CONFIRMAR** (guía ASEA).

### 4.3 Ingreso
- **Ventanilla/Oficialía de partes ASEA** u **OPE 2.0** (optativa) [F13].
- No confundir con la **Ventanilla Electrónica Ambiental de SEMARNAT** (obligatoria para trámites SEMARNAT desde acuerdo DOF 11-sep-2026) [F15].

---

## 5. Trámite

| Dato | Valor | Fuente |
|---|---|---|
| Autoridad | ASEA (Unidad de Gestión Industrial / Dirección General competente → **POR CONFIRMAR** tras reorganización 2025) | [F8] |
| Homoclaves | ASEA-00-015-A (particular), ASEA-00-015-B (regional), ASEA-00-015-C (particular con riesgo) | [F7][F8][F28] |
| Integración de expediente | 10 días | [F2 art. 21] |
| Consulta pública | A solicitud de cualquier persona de la comunidad, dentro de 10 días tras la publicación en Gaceta; reunión pública si hay riesgo o desequilibrio grave | [F1 art. 34] (detalle **POR CONFIRMAR** texto) |
| Información adicional | Por única vez, dentro de 40 días siguientes a la integración; **suspende** el plazo de 60 días | [F2 art. 22] |
| Suspensión máxima | 60 días | [F1 art. 35 Bis] |
| Resolución | 60 días desde recepción; ampliable hasta 60 más por complejidad | [F1 art. 35 Bis] |
| Sentidos | Autorizar · autorizar condicionado · negar | [F1 art. 35] |
| Prevención por requisitos (LFPA) | Dentro del primer tercio del plazo (o 10 días hábiles); plazo para subsanar **no menor a 5 días hábiles**; si no se subsana → **desechamiento** | [F3 art. 17-A] |
| Vigencia | La fija la resolución (plazos por etapa) → **POR CONFIRMAR** regla general | — |
| Modificaciones / prórrogas | ASEA-00-039 | [F9] |
| Garantías/seguros | Pueden exigirse cuando haya daños graves | [F1 art. 35][F2 art. 51] (**POR CONFIRMAR** artículo) |
| Obligaciones posteriores | Cumplir términos y condicionantes; informes de cumplimiento con la periodicidad que fije la resolución; avisos de inicio/conclusión de etapas | Resolución individual (**POR CONFIRMAR** formato genérico) |

---

## 6. Causas de prevención, desechamiento y negativa

### 6.1 Prevención (formal, al ingresar)
- Falta poder, identificación, pago o formato → [F3 art. 17-A].
- Pago con cuota desactualizada (LFD 2026) → [F25].
- Modalidad equivocada (presentar 015-A cuando hay actividad altamente riesgosa) → práctica; **POR CONFIRMAR** si ASEA desecha o previene.

### 6.2 Información adicional (de fondo)
- Insuficiencias "que impidan la evaluación" [F2 art. 22]: SA mal delimitado, línea base sin campo, vinculación incompleta, matriz sin criterios, medidas genéricas, inconsistencias MIA–ERA–planos.

### 6.3 Desechamiento
- No desahogar la prevención en plazo [F3 art. 17-A].
- No presentar la información adicional dentro de la suspensión → consecuencia exacta **POR CONFIRMAR** (desechamiento vs. resolución con lo que obra).

### 6.4 Negativa [F1 art. 35]
1. Contravención a la LGEEPA, reglamentos, **NOM** y demás disposiciones (incluye POET/ANP).
2. Que la obra propicie que especies sean declaradas amenazadas o en peligro de extinción, o afecte a alguna de ellas.
3. **Falsedad** en la información sobre impactos ambientales.

---

## 7. Mapeo O.M.E.G.A.

| Paso | Hoy (roadmap Pilar B) | Estado | Falta |
|---|---|---|---|
| P0 modalidad/homoclave | — | FALTA | Árbol de decisión + tabla de Listados de sustancias |
| P1 insumos | — | FALTA | Formulario de captura con tipos y validación |
| P2–P3 caps. I–II | Word MIA | PARCIAL | Plantilla alineada a guía ASEA 2026 |
| P4 vinculación | — | FALTA | Base de instrumentos (LGEEPA, NOM, POET) con artículos citables |
| P5 sistema ambiental | — | FALTA | Ingesta de capas oficiales con fuente/fecha; mapas |
| P6 matriz Leopold | Matriz de Leopold | TIENE | Añadir Conesa y trazabilidad acción→impacto→medida |
| P7 mitigación | Programa de mitigación | TIENE | Indicadores, responsables, costo; PVA |
| P8–P9 | Word | PARCIAL | Escenarios y anexo metodológico |
| P10 ERA | Pilar A | PARCIAL | Variante ERA (no solo ARSH) |
| P12–P14 expediente/ingreso | — | FALTA | Generador de solicitud, control de firmas, pago, foliado |
| G0–G9 | — | FALTA | **Motor de validación** con reglas de consistencia transversal |
| P15–P16 seguimiento | — | FALTA | Calendario de plazos y de condicionantes |

---

## Tabla de fuentes

| F# | Documento | Emisor | Fecha | Artículo/uso | URL |
|---|---|---|---|---|---|
| F1 | Ley General del Equilibrio Ecológico y la Protección al Ambiente | Congreso / Cámara de Diputados | Texto vigente (última reforma **POR CONFIRMAR**) | arts. 28, 30, 34, 35, 35 Bis, 35 Bis 1 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LGEEPA.pdf ; apoyo https://mley.mx/LGEEPA/articulo/35-bis/ |
| F2 | Reglamento de la LGEEPA en materia de Evaluación del Impacto Ambiental | Ejecutivo Federal | DOF 30-05-2000, últ. ref. 31-10-2014 | arts. 5, 11, 12, 13, 17, 21, 22, 36, 51 | https://paot.org.mx/centro/reglamentos/fed/pdf/2019/RGTO_LGEEPA_%20EVAL_IMPACTO_AMB_31_10_2014.pdf ; art. 22: https://mley.mx/Reg_LGEEPA_MEIA/articulo/22/ |
| F3 | Ley Federal de Procedimiento Administrativo | Congreso | últ. ref. consultada DOF 18-05-2018 | arts. 15, 17-A, 19 | https://portalhcd.diputados.gob.mx/LeyesBiblio/pdf/112_180518.pdf ; https://mley.mx/LFPA/articulo/17-A/ |
| F4 | Guía para la presentación de la MIA del Sector Hidrocarburos, modalidad Particular | ASEA | listada en página de guías (2026, fecha exacta **POR CONFIRMAR**) | estructura, matriz etapa-actividad | https://www.gob.mx/cms/uploads/attachment/file/1059319/014_GU_A_MIA_SH_PARTICULAR.pdf |
| F5 | Guía MIA modalidad Regional | ASEA | **POR CONFIRMAR** | estructura regional | https://www.gob.mx/cms/uploads/attachment/file/789437/Gu_a_MIA-R.pdf |
| F6 | Página "Guías" ASEA | ASEA | consulta 2026 | índice de guías | https://www.gob.mx/asea/acciones-y-programas/guias-420185 |
| F7 | Ficha ASEA-00-015-C | CONAMER | consulta 2026 | homoclave MIA-P con riesgo | https://catalogonacional.gob.mx/FichaTramite/ASEA-00-015-C.html |
| F8 | Manual de procedimientos de la Evaluación de Impacto Ambiental | ASEA | 15-12-2020 | 015-A/B/C | https://www.gob.mx/cms/uploads/attachment/file/621408/Manual_de_procedimientos_Impacto_Ambiental_20201215_VF.pdf |
| F9 | Manual de modificación a proyectos autorizados (ASEA-00-039) | ASEA | 08-12-2023 | modificaciones | https://www.gob.mx/cms/uploads/attachment/file/881893/Manual_de_Modificacion_a_proyectos_a_autorizados_de_impacto_ambiental__08.12.2023.pdf |
| F11 | Acuerdo de acciones de simplificación de trámites ASEA | ASEA | DOF 05-11-2025 (según despachos) | formatos FF-ASEA, plazos | https://sidof.segob.gob.mx/notas/docFuente/5771951 ; apoyo https://www.gtlaw.com/en/insights/2025/11/simplificacion-de-tramites-modificacion-y-expedicion-ante-la-agencia-nacional-de-seguridad-industrial |
| F13 | Reglas Generales de la Oficialía de Partes Electrónica (OPE 2.0) | ASEA | DOF 03-07-2025 | ingreso electrónico optativo | apoyo https://www.gtlaw.com/ar/insights/2025/7/publicacion-reglas-generales-asea ; https://hlc.com/es/publications/asea-lanza-ope-20-nueva-era-para-tramites-electronicos-en-el-sector-hidrocarburos |
| F14 | Acuerdo de simplificación en materia de impacto ambiental (SEMARNAT) | SEMARNAT | DOF 01-04-2026 | fusión 04-002-A/B (solo SEMARNAT) | https://dof.gob.mx/nota_detalle.php?codigo=5783845&fecha=01%2F04%2F2026 |
| F15 | Acuerdo de trámites habilitados en Ventanilla Electrónica Ambiental | SEMARNAT | DOF 11-09-2026 | ingreso electrónico SEMARNAT | apoyo https://www.gtlaw.com/ar/insights/2026/10/tramites-en-materia-de-impacto-ambiental-habilitados-en-la-ventanilla-electronica |
| F18 | Guía para la presentación del Estudio de Riesgo, modalidad Análisis de Riesgo | ASEA | **POR CONFIRMAR** | ERA anexo a MIA | https://www.gob.mx/cms/uploads/attachment/file/217544/ASEA-00-015-B_gu_a_estudio_de_riesgo.pdf |
| F25 | Ley Federal de Derechos | Congreso | cuotas 2026 vía RMF Anexo 4 (DOF 28-12-2025) | art. 194-H | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFD.pdf ; https://mley.mx/LFD/articulo/194-h/ |
| F26 | Ley del Sector Hidrocarburos | Congreso | DOF 18-03-2025 | marco sectorial | https://www.diputados.gob.mx/LeyesBiblio/ref/lsh.htm |
| F28 | Ficha ASEA-00-015-A (Ventanilla Única) | SE / ASEA | consulta 2026 | homoclave MIA-P | https://ventanillaunica.economia.gob.mx/procedure/632/step/706?l=es |
| F29 | Consultoras (apoyo, no normativo) | APEN, HME | 2025-2026 | práctica, nº de capítulos | https://apen.mx/consultas/que-es-la-mia ; https://consultinghme.com/servicios/estudios/impacto-ambiental/manifestacion-impacto-ambiental/ |
| F31 | Gaceta ASEA (ej. No. ASEA/33/2025) | ASEA | 2025 | publicación de ingresos | https://biblioteca.semarnat.gob.mx/janium/Documentos/Ciga/Libros2013/GACETA_33_2025.pdf |

## POR CONFIRMAR
1. Lista exacta de capítulos de la guía ASEA MIA-P 2026 (¿9 capítulos? ¿se mantiene resumen ejecutivo?).
2. Número de formato FF-ASEA de solicitud vigente tras el acuerdo de 5-nov-2025.
3. Si ASEA-00-015-A/B/C están habilitados en OPE 2.0.
4. Si ASEA adoptó en 2026 una fusión equivalente a SEMARNAT-04-002 (A+B).
5. Cuota LFD 194-H 2026 por nivel/modalidad.
6. Cómputo (hábiles/naturales) del plazo de 60 días y consecuencia de no responder la información adicional.
7. Formato y datum de coordenadas y archivos SIG exigidos.
8. Texto vigente de LGEEPA art. 34 (consulta pública) y art. 35 tras reformas recientes.
9. Unidad administrativa ASEA competente tras la reorganización 2025.
10. Citas DOF exactas del Primer (1990) y Segundo (1992) Listados de actividades altamente riesgosas.
