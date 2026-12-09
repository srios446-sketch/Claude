# O.M.E.G.A. · Cursos e instructivos oficiales para MIA, ARSH/ERA y SASISOPA (ASEA)

> Subagente B · Corte: **9 de diciembre de 2026** · Elaborado para Sebastian
> **Método:**
> - **Fase 1:** búsqueda web.
> - **Fase 2:** descarga directa de los PDF y páginas oficiales (gob.mx, dof.gob.mx), guardados en `/tmp/claude-0/s/521579700712/scratchpad/descargas/b_cursos/`. Se leyeron índices, homoclaves y reglas de prevención en el texto primario.
> - **Límite:** catalogonacional.gob.mx respondió **403 (Access Denied)** incluso con curl, así que las **fichas CONAMER** no se pudieron leer directamente.
>
> **Convención:**
> - [F#] = fuente en la tabla final.
> - **✔** = verificado en el documento primario descargado.
> - **(2ª)** = fuente secundaria (consultora, despacho o agregador), no oficial.

---

## TL;DR (la respuesta primero)

- → **La página "Guías" de la ASEA (actualizada el 24-feb-2026) publica 17 guías.** Se republicaron como lote numerado; los PDF se generaron el 18-nov-2025 ✔ [F1]. Para O.M.E.G.A. las **4 guías núcleo** son:
  1. **Guía MIA Sector Hidrocarburos, modalidad Particular** (014): 73 pp, capítulos I–VIII ✔ [F2]
  2. **Guía MIA Sector Hidrocarburos, modalidad Regional** (015): 72 pp, capítulos I–VIII, con impactos acumulativos y SAR ✔ [F4]
  3. **Guía para la elaboración del ARSH** (002): **"Julio de 2020"**, 49 pp, índice completo verificado. La ASEA indica que sirve para el **ER y el ERA** ✔ [F9][F10]
  4. **Guía para la conformación del SASISOPA de Expendio al Público** (003): 81 pp, elementos 6.1–6.19 ✔ [F16]
- → **Complementos oficiales de la misma página:**
  - Guía del **PPA** (011), **LOPA** (006), **RSPA** (012), **IBR** (001)
  - **Indicadores SASISOPA** (005), **PML/seguros** (008), **Residuos** (007), **Cierre, desmantelamiento y abandono** (004)
  - **ETJ-CUSTF** (009) y compensación CUSTF (010), **ABAN** (016)
  - **Línea Base Ambiental** terrestre y marina (017 y 018) ✔ [F1]
- → **Homoclaves verificadas en el texto primario:**
  - **MIA** ✔ [F7]:
    - **ASEA-00-015-A** = particular sin actividad altamente riesgosa (AAR)
    - **ASEA-00-015-C** = particular con AAR
    - **ASEA-00-015-B** = regional con AAR
    - **ASEA-00-024** = regional sin AAR
  - **SASISOPA Industrial** ✔ [F18]:
    - **ASEA-00-021** = registro (constancia + CURR)
    - **ASEA-00-022** = autorización por proyecto
    - **ASEA-00-025** = aviso de modificación
    - **ASEA-00-026 a 029** = seguimiento (informes semestrales, desempeño anual, hallazgos y auditoría externa)
  - **SASISOPA Comercial** ✔ [F17]:
    - **ASEA-01-005** = expendio
    - **ASEA-01-006** = conformación de distribución
    - **ASEA-01-007** = autorización de distribución
  - **ERA de instalaciones en operación:** **ASEA-00-032** [F12] (ficha no leída directamente).
- → **Reglas anti-rechazo verificadas** ✔ [F7][F17]:
  - **Prevención:** la ASEA la emite **una sola vez**, dentro de el primer tercio del plazo de resolución (LFPA 17-A; 10 días hábiles solo de no requerirse resolución alguna; ver 05_legal). Tienes **≥5 días hábiles** para subsanar. Si no la desahogas, o la desahogas "en tiempo pero no en forma", el trámite **se desecha** (art. 17-A LFPA).
  - **Información adicional de la MIA:** la ASEA la pide dentro de 40 días hábiles. Tienes **máx. 60 días hábiles** para entregarla; si no, hay **caducidad**.
  - **MIA con actividad altamente riesgosa:** sin **pago de derechos del ERA** o sin el **ERA en físico y electrónico**, la ASEA aplica apercibimiento y luego **desechamiento por omisión de pago**.
- → **Cambios 2025 verificados** ✔:
  - **OPE 2.0** (DOF 03-jul-2025): su uso es **OPCIONAL**; la vía presencial por AAR sigue viva [F60].
  - **Acuerdo de simplificación** (DOF 05-nov-2025): **no toca MIA, SASISOPA ni riesgo**. Solo cambia licencias de funcionamiento de estaciones de servicio, LAU, avisos y dictámenes de NOM, y los formatos FF-ASEA-022/023/061/062 [F28].
- → **Cursos:**
  - **IMP "Implementación del SASISOPA (Industrial)"**: 24 h, Teams, 19–23 oct 2026, con costo ✔ [F39]
  - **CONOCER EC1030** (evaluar conformación e implementación del SASISOPA) y **EC1029** (auditoría externa) [F35][F36][F37]
  - **Diplomado en Evaluación del Impacto Ambiental**, UNAM Facultad de Ciencias (5ª edición en preparación) [F40]
  - **DNV Phast** en español (SA-01 USD 2,400, fechas de 2025) **(2ª)** [F42]
  - **ALOHA** (gratuito) [F43]

---

## 1. Guías, instructivos y formatos OFICIALES

### 1.1 Tabla de guías oficiales (núcleo)

| # | Documento (nombre exacto) | Emisor | Fecha / versión | Trámite / homoclave | Qué contiene (✔ = leído en el PDF) | Liga |
|---|---|---|---|---|---|---|
| G1 | **Guía para la presentación de la Manifestación de Impacto Ambiental del Sector Hidrocarburos, Modalidad Particular** | ASEA | PDF "014", 73 pp, generado el 18-nov-2025; página actualizada el 24-feb-2026. Cita los Lineamientos de residuos (DOF 21-may-2020). Existe versión previa (archivo 789436) [F3] | **ASEA-00-015-A** (sin AAR) / **ASEA-00-015-C** (con AAR) ✔ [F7] | ✔ **Objeto:** orientativa, "no funge como instrumento normativo". ✔ **Índice:** **I** Datos generales del proyecto, Regulado y responsable (incluye la **carta responsiva bajo protesta** firmada por quien elabora y quien suscribe, arts. 35 Bis 1 LGEEPA y 36 REIA; el nombre del proyecto debe **coincidir exactamente** en constancia, escrito, declaración, capítulos y resumen; la naturaleza del proyecto se ubica en el art. 3 fr. XI de la Ley ASEA). **II** Descripción del proyecto (II.1–II.9, incluye etapas y residuos). **III** Vinculación (III.1 tratados → III.11 DACG). **IV** Sistema Ambiental (delimitación, caracterización, cambio climático, capacidad de carga, diagnóstico). **V** Impactos (identificación, caracterización, valoración, residuales). **VI** Medidas (jerarquía de mitigación, cambio climático, PVA, montos para fianzas). **VII** Pronósticos (escenarios sin proyecto, con proyecto y con medidas). **VIII** Formatos, glosario y bibliografía. ⚠️ **No trae apartado de riesgo:** el estudio de riesgo se arma con G3 | [F2] |
| G2 | **Guía para la presentación de la MIA del Sector Hidrocarburos, Modalidad Regional** | ASEA | PDF "015", 72 pp, 18-nov-2025 | **ASEA-00-024** (sin AAR) / **ASEA-00-015-B** (con AAR) ✔ [F7] | ✔ Misma estructura I–VIII, con **Sistema Ambiental Regional (SAR)** y **V.5 Impactos acumulativos** | [F4] |
| G3 | **Guía para la elaboración del Análisis de Riesgo para el Sector Hidrocarburos** | ASEA | Portada "**JULIO DE 2020**", 49 pp. Republicada como "002" (18-nov-2025); la versión web de 2020 se llama "10.08.2020". 1ª edición de 2018 **(2ª)** | Sin trámite propio. Se usa en MIA con AAR (ER), **ERA ASEA-00-032**, SASISOPA, PRE y PPA [F10][F12] | ✔ **Índice:** 1 Objetivo · 2 Alcance · 3 Generalidades · 4 Definiciones · **5 Contenido del ARSH:** 5.1 Descripción del proyecto (incluye ductos, pozos y transporte por otros medios); 5.2 Proceso; 5.3 Entorno; 5.4 Análisis y evaluación (5.4.1 identificación de peligros y **jerarquización**, 5.4.2 **análisis cuantitativo**: frecuencias y consecuencias); 5.5 **radios de afectación en planos**; 5.6 vulnerabilidad e **interacciones de riesgo**; 5.7 reposicionamiento de escenarios; 5.8 sistemas de seguridad y medidas; 5.9 conclusiones; 5.10 resumen ejecutivo · **6 LOPA**. **Anexos:** 1 flujograma, 2 y 3 datos de escenarios (incluye derrames), 4 planos, **5 Reporte de Informe Técnico**, 6 reporte LOPA. Aplica el principio **ALARP** ✔ | [F9] |
| G4 | **Guía para la elaboración del Programa para la Prevención de Accidentes del Sector Hidrocarburos** | ASEA | PDF "011" (18-nov-2025) | Se ingresa **junto con el ERA** (ASEA-00-032) [F12] | Índice parcial: objetivo, campo de aplicación, términos y generalidades (resto POR CONFIRMAR) | [F62] |
| G5 | **Guía para la conformación del SASISOPA aplicable a las actividades de Expendio al Público de Gas Natural, Gas LP y Petrolíferos** | ASEA | PDF "003", 81 pp (18-nov-2025). Versiones previas: 20-jul-2020 y "VALIDADA FINAL" | **ASEA-01-005** ✔ [F17] | ✔ **Índice:** 1 Objeto · 2 Alcance · 3 Términos · 4 Generalidades · 5 Cómo utilizar la guía · **6 Elementos de la DACG SASISOPA Expendio:** 6.1 Política · 6.2 Identificación de peligros y aspectos ambientales · 6.3 Análisis de riesgo · 6.4 Requisitos legales · 6.5 Objetivos, metas e indicadores · 6.6 Funciones · 6.7 Competencia y capacitación · 6.8 Comunicación · 6.9 Control de documentos · 6.10 Mejores prácticas · 6.11 Control de actividades · 6.12 Integridad mecánica · 6.13 Contratistas · 6.14 Emergencias · 6.15 Monitoreo · 6.16 Auditorías · 6.17 Investigación de incidentes · 6.18 Revisión de resultados · 6.19 Informes de desempeño · Anexos. **No crea requisitos distintos a las DACG (2ª)** | [F16] |
| G6 | Guía de **Indicadores** de desempeño SASISOPA (005) · **LOPA** (006) · **RSPA** (012) · **IBR** (001) · **PML** (008) · **Residuos** (007) · **Cierre, desmantelamiento y abandono** (004) · **ETJ-CUSTF** (009) · compensación CUSTF (010) · **ABAN** (016) · **Línea Base Ambiental** terrestre y marina (017, 018) | ASEA | Lote del 18-nov-2025 | Varios | Títulos ✔; contenido POR CONFIRMAR | [F1] |
| G7 | **Manual de Procedimientos de la Evaluación de Impacto Ambiental** | ASEA (UGI) | 15-dic-2020 | ✔ 4 trámites: 015-A, 015-B, 015-C y 024 | ✔ **7 procedimientos:** recibir, evaluar, publicar en Gaceta Ecológica, solicitar opinión técnica, etc. ✔ Plazos de prevención e información adicional y regla UGI-MIA-RO-09 sobre el ERA (ver §3) | [F7] |
| G8 | **Manual de Procedimientos de la Evaluación del SASISOPA Comercial** | ASEA (UGI) | **Versión 2.0, agosto 2025** (publicado el 12-sep-2025) | ✔ ASEA-01-005 (registro de conformación y autorización, expendio, "por sistemas" y "por proyecto") · **ASEA-01-006** (constancia de conformación + **CURR**, distribución de gas LP y petrolíferos) · **ASEA-01-007** (autorización, distribución, por proyecto) | ✔ Ingreso **presencial (AAR) o digital (OPE)**. Transcribe el art. 17-A LFPA (prevención y desechamiento) | [F17] |
| G9 | **Manual de Procedimientos de Conformación y Autorización de SASISOPA Industrial** | ASEA (UGI) | **Versión 02, septiembre 2024** (v01 nov-2021); republicado como "076" | ✔ **ASEA-00-021** registro (constancia + CURR) · **ASEA-00-022** autorización por proyecto · **ASEA-00-025** aviso por modificación del proyecto · **ASEA-00-026** informes semestrales del programa de implementación · **ASEA-00-027** informe anual de desempeño · **ASEA-00-028** informes semestrales del plan de atención de hallazgos · **ASEA-00-029** informe de auditoría externa · **ASEA-2020-005-003-A** aviso de cambio de datos · **ASEA-2020-005-004-A** aviso de conclusión | Cita las DACG de 2016 y sus reformas del 04-jul-2018 y 04-may-2020 ✔ | [F18] |
| G10 | **DACG SASISOPA Industrial** (Lineamientos para la conformación, implementación y autorización de los SA…) | ASEA / DOF | DOF 13-may-2016; reformas 04-jul-2018 y 04-may-2020 [F20] | — | Auditoría externa **al menos cada 2 años**; informe + plan de atención en **20 días hábiles** [F20] | [F20] |
| G11 | Manual de Procedimientos de **Riesgo Ambiental** | ASEA (UGI) | oct/nov-2023 [F14] | ERA (ASEA-00-032) + **aprobación del PPA** | — | [F14] |
| G12 | Manual de **modificaciones** a proyectos autorizados (IA) · Manual del **Informe Preventivo** | ASEA | 08-dic-2023 · 17-jul-2023 | **ASEA-00-039** · **ASEA-00-041** | — | [F50][F51] |
| G13 | Manual de Procedimientos del **Informe SASISOPA** ("045") | ASEA | Lote reciente | Seguimiento | POR CONFIRMAR | [F21] |
| G14 | **Guía MIA Regional** (DGIRA, dic-2019) y Guía MIA Regional (ene-2022) | SEMARNAT | 2019 / 2022 | SEMARNAT-04-003 (referencia) | Complementaria. La vinculación "no debe limitarse a enlistar y transcribir" **(dato de búsqueda)** [F33] | [F33] |
| G15 | **Formato FF-SEMARNAT-118** (MIA-P con AAR) | SEMARNAT | — | Referencia | Resumen, medio magnético, extracto en diario, declaración bajo protesta [F34] | [F34] |

### 1.2 Plataforma, simplificación y terceros

| Material | Emisor | Fecha | Lo clave | Liga |
|---|---|---|---|---|
| **Reglas Generales para el funcionamiento de la OPE 2.0** | ASEA / DOF | **03-jul-2025** ✔ | Art. 1: el uso de la OPE 2.0 **"será opcional"**; se puede presentar en el **AAR u Oficialía de Partes**. Portal **portalope.asea.gob.mx**. Usa **e.firma** + **Llave MX** (lineamientos DOF 06-feb-2025). Art. 13: si la OPE falla, se ingresa presencial ✔ | [F60] |
| **Manual de usuario de inscripción OPE 2.0** (41 pp) | ASEA | 2025 | Paso a paso de la inscripción; soporte soporte_ope2.0@asea.gob.mx **(dato de búsqueda)** | [F26] |
| **Acuerdo de simplificación de trámites ASEA** | ASEA / DOF | **05-nov-2025** ✔ | Fusiona licencias de estaciones de servicio en **ASEA-2025-005-012-A** (sin croquis). Avisos y dictámenes de NOM pasan a **ASEA-2025-005-006-A** (formato FF-ASEA-062). **LAU ASEA-03-001** baja de 96 a 70 días (formato FF-ASEA-022). Modifica FF-ASEA-061 (emisiones, ASEA-2025-005-011-A). Los trámites ingresados antes se resuelven con las reglas previas. ✔ **No menciona MIA, SASISOPA ni riesgo** | [F28] |
| DACG de Terceros (nueva) | ASEA / DOF | 03-abr-2023 | Régimen de terceros autorizados | [F23] |
| Lineamientos de auditores externos | ASEA | 2018 | Requisitos para auditores externos del SA | [F22] |
| **Padrones de terceros** (auditoría externa / SASISOPA Comercial / Industrial) | ASEA | Cortes 03-may-2024 | **Valida al tercero antes de contratarlo** | [F24] |

---

## 2. Cursos y capacitación

| # | Curso / certificación | Proveedor | Tipo | Modalidad | Duración | Costo | Vigencia / fechas | Liga |
|---|---|---|---|---|---|---|---|---|
| C1 | **"Implementación del SASISOPA (Industrial)"** | **Instituto Mexicano del Petróleo (IMP)** | Oficial-gubernamental ✔ | En línea (MS Teams) | **24 h** (L–J 9–14, V 9–13) | Pago por transferencia; **monto POR CONFIRMAR** (contacto bmlopez@imp.mx) | **19–23 oct 2026** (ya pasó; único curso del catálogo IMP 2026). Temario ✔: fundamento legal, DACG, elementos, vinculación con otras DACG, "Guía para la elaboración de un SASISOPA Industrial", terceros | [F39] |
| C2 | **EC1030**: Evaluación de la conformación y del programa de implementación del SASISOPA | CONOCER / Comité de Gestión por Competencias de la ASEA | Certificación oficial | Evaluación en ECE/OC | N/A | POR CONFIRMAR | Publicado en 2018; **vigencia POR CONFIRMAR** en RENEC | [F35][F36] |
| C3 | **EC1029**: Auditoría externa a la operación y desempeño del SASISOPA | CONOCER / ASEA | Certificación oficial | Evaluación | N/A | POR CONFIRMAR | POR CONFIRMAR **(2ª)** | [F35][F37] |
| C4 | **EC1131**: Personal de Tercero Autorizado/Aprobado del SH | CONOCER | Certificación oficial | Evaluación | N/A | POR CONFIRMAR | EC1131.01 (2025) | [F37] |
| C5 | EC1794 (auditoría de sistemas de gestión ambiental) · EC1796 (cierre de auditorías de procesos SH) | CONOCER | Certificación oficial | Evaluación | N/A | POR CONFIRMAR | 2026 | [F38] |
| C6 | **Curso MIA** (presentaciones: instrumento de política ambiental, estudio de riesgo ambiental, etc.) | SEMARNAT (SRA/DGIRA) | Material oficial | PDF | Por módulos | Gratis | ~2023 | [F32] |
| C7 | Presentación "Materiales peligrosos" (PHAST/ALOHA; radios de 12.5–37.5 y 5 kW/m²) | Material alojado en gob.mx | Material | PDF | — | Gratis | — | [F47] |
| C8 | **Diplomado en Evaluación del Impacto Ambiental** | **UNAM Facultad de Ciencias** + CEJA | Universitario | Presencial + Zoom | 4ª ed.: 6-feb a 29-may-2026 | POR CONFIRMAR (15% de descuento por pago anticipado) | **5ª edición en preparación** | [F40] |
| C9 | Diplomado de Evaluación de Impacto, Auditoría y Gestión Ambiental | UNAM FES Iztacala | Universitario | POR CONFIRMAR | 280 h | Inscripción $3,800 | POR CONFIRMAR | [F41] |
| C10 | Diplomado Interdisciplinario en Derecho Energético (11ª ed.) | UNAM IIJ | Universitario | A distancia | POR CONFIRMAR | POR CONFIRMAR | Inscripción ene–abr 2026 (cerrada) | [F59] |
| C11 | **Phast** SA-00 e-learning · SA-01 · SA-03/05 · SA-16 | **DNV** (DNV México, en español) | Comercial **(2ª)** | En línea en vivo | SA-01: 3 días | SA-01 **USD 2,400**; SA-16 USD 950 | Fechas MX de 2025; **2026–27 POR CONFIRMAR** | [F42] |
| C12 | ALOHA / CAMEO | US EPA (software gratuito) | Oficial extranjero | — | — | Gratis | La EPA no ofrece hoy capacitación propia | [F43] |
| C13 | Evaluación de consecuencias con ALOHA (Módulo III) | IIAR (CDMX) | Comercial **(2ª)** | Presencial | 24 h | POR CONFIRMAR | POR CONFIRMAR | [F46] |
| C14 | **HAZOP** (16 h) · **LOPA** (8 h) · PHA con DC-3 | MCG México | Comercial **(2ª)** | Presencial / en línea | 16 h / 8 h | LOPA en línea $4,499 MXN | 2025–2026 | [F44] |
| C15 | HAZOP para petróleo, petroquímica y gas | UTN Buenos Aires | Universitario extranjero **(2ª)** | En línea | 4 semanas | ~MX$2,571 | oct-2026 | [F45] |
| C16 | HAZOP avanzado | Global Safety Solutions | Comercial **(2ª)** | Virtual | 16 h | "$300" | — | [F54] |
| C17 | **Convención ONEXPO 2026** (sesiones sobre NOM-023-ASEA) | ONEXPO | Asociación | Presencial (Mérida) | 12–15 may 2026 | POR CONFIRMAR | Anual | [F48] |
| C18 | Webinars de AMEXHI / AMEGAS / AMEXGAS | Asociaciones | — | — | — | — | **POR CONFIRMAR: no encontré oferta formal 2026** | — |
| C19 | Curso propio de la ASEA para regulados | ASEA | — | — | — | — | **POR CONFIRMAR: no encontré oferta vigente** | — |

---

## 3. Materiales que enseñan explícitamente errores comunes o causas de prevención/rechazo

- → **[F7] Manual de Evaluación de Impacto Ambiental (ASEA, 2020).** Es **la fuente oficial más útil para "cero rechazos"** ✔:
  - **Prevención:** la ASEA la emite dentro de **el primer tercio del plazo de resolución (LFPA 17-A; 10 días hábiles solo de no requerirse resolución alguna; ver 05_legal)** desde la recepción. El plazo para subsanar es **≥5 días hábiles**. Si no la desahogas, o la desahogas **"en tiempo pero no en forma"**, el trámite **se desecha** (art. 17-A LFPA).
  - **Información adicional:** la ASEA la pide dentro de **40 días hábiles** desde la integración del expediente. Tienes **máx. 60 días hábiles** para responder; si no, la ASEA declara la **caducidad** (art. 60 LFPA y 22 REIA).
  - **Regla UGI-MIA-RO-09:** si la actividad es altamente riesgosa, el evaluador verifica (a) el **pago de derechos del ERA** y (b) el **ERA en físico y electrónico**. Si falta algo, primero hay apercibimiento y luego **"Desechamiento por omisión de pago correcto"**.
- → **[F17] Manual SASISOPA Comercial (v2.0, ago-2025):** define el "oficio de prevención" y el "desechar el trámite", y transcribe el art. 17-A LFPA:
  - La prevención se hace **una sola vez**, dentro del **primer tercio** del plazo de respuesta.
  - Si la ASEA no previene en tiempo, **no puede desechar por incompleto**.
  - Su diagrama de flujo pregunta "¿Desahogo de la prevención establecida?" ✔
- → **[F2] Guía MIA-P (014):** el **nombre del proyecto debe coincidir exactamente** en todos los documentos. Exige la **carta responsiva bajo protesta** firmada por quien elabora **y** quien suscribe ✔. La guía no es vinculante: lo que obliga es la ley y el reglamento ✔.
- → **[F9] Guía ARSH:** incluye **Anexo 5, "Reporte de Informe Técnico"**, y anexos de datos de escenarios. Usarlos como plantilla reduce omisiones ✔. La ASEA recomienda **usar la versión más reciente** al actualizar un AR [F10].
- → **[F31] Presentación UGI-ASEA SASISOPA (ago-2020, vía SlideShare, 2ª).** Es la única lista explícita de causas de prevención:
  - Pago que no corresponde al trámite
  - Errores de captura (razón social)
  - **Anexo I mal llenado**
  - **Dictamen del tercero sin Acta ni Lista de Verificación**
- → **[F12] Ficha ASEA-00-032:** el ERA y el PPA se ingresan **simultáneamente**.
- → Consultoras **(2ª)** coinciden en estos errores de fondo:
  - SASISOPA "de catálogo" sin evidencia de aplicación
  - Planos que no coinciden con la memoria técnica
  - SASISOPA elaborado pero nunca registrado

---

## 4. Ruta de aprendizaje recomendada (orden para Sebastian)

1. **Semana 1 · Reglas del juego:**
   - **Reglas OPE 2.0** (opcional, pero conviene usarla) + manual de inscripción [F60][F26]
   - **Acuerdo de simplificación** (para saber qué *no* cambió) [F28]
   - Saca tu e.firma + Llave MX.
2. **Semana 1–2 · Cómo te evalúan:**
   - **Manual de Evaluación de IA (2020)** [F7]
   - **Manual SASISOPA Comercial v2.0 (2025)** [F17]
   - **Manual SASISOPA Industrial v02 (2024)** [F18]
   - Manual de Riesgo Ambiental [F14]
   - → Convierte sus reglas (prevención, caducidad, pago del ERA, coincidencia de nombres) en la **checklist anti-rechazo** de O.M.E.G.A.
3. **Semana 2–3 · MIA:** Guía MIA-P (014) [F2] → MIA-R (015) [F4] → apoyo con Guía MIA-R DGIRA y "Curso MIA" SEMARNAT [F33][F32].
4. **Semana 3–4 · Riesgo:**
   - **Guía ARSH (002/2020)** [F9] → **Guía PPA (011)** [F62] → **Guía LOPA (006)** [F1]
   - En paralelo: ALOHA gratis o Phast SA-00 [F43][F42]; después **HAZOP 16 h + LOPA 8 h** [F44]
5. **Semana 5 · SASISOPA:**
   - **Guía de conformación Expendio (003)** [F16] → DACG Industrial vigente [F20] → **Guía de Indicadores (005)** [F1]
   - Terceros: DACG 2023, lineamientos de auditores y padrón [F23][F22][F24]
   - Errores comunes [F31]
6. **Mes 2–3 · Credenciales:** siguiente edición del **curso IMP** [F39]; certificación **EC1030**, y **EC1029** si vas a auditar [F36][F37].
7. **Semestre · Profundidad:** **Diplomado EIA UNAM-FC, 5ª edición** [F40].

---

## 5. Tabla de fuentes

| F# | Fuente | Emisor | Tipo | Fecha | URL |
|---|---|---|---|---|---|
| F1 | Página "Guías" ASEA (17 guías) ✔ | ASEA | Oficial | 24-feb-2026 | https://www.gob.mx/asea/acciones-y-programas/guias-420185 |
| F2 | Guía MIA SH Particular (014) ✔ | ASEA | Oficial | PDF del 18-nov-2025 | https://www.gob.mx/cms/uploads/attachment/file/1059319/014_GU_A_MIA_SH_PARTICULAR.pdf |
| F3 | Guía MIA-P SH (versión previa) | ASEA | Oficial | s/f | https://www.gob.mx/cms/uploads/attachment/file/789436/Gu_a_MIA-P.pdf |
| F4 | Guía MIA SH Regional (015) ✔ | ASEA | Oficial | PDF del 18-nov-2025 | https://www.gob.mx/cms/uploads/attachment/file/1059321/015_GU_A_MIA_SH_REGIONAL.pdf |
| F5 | Ficha ASEA-00-015-C (no legible: 403) | CONAMER / ASEA | Oficial | s/f | https://catalogonacional.gob.mx/FichaTramite/ASEA-00-015-C.html · https://www.gob.mx/asea/documentos/asea-00-015-c |
| F6 | Ficha ASEA-00-015-B (no legible: 403) | CONAMER | Oficial | s/f | https://catalogonacional.gob.mx/FichaTramite?traHomoclave=ASEA-00-015-B |
| F7 | Manual de Procedimientos de Evaluación de IA ✔ | ASEA | Oficial | 15-dic-2020 | https://www.gob.mx/cms/uploads/attachment/file/621408/Manual_de_procedimientos_Impacto_Ambiental_20201215_VF.pdf |
| F8 | VUT: MIA SH particular (633) / regional (632) | SE / ASEA | Oficial | modif. 24-abr-2026 | https://ventanillaunica.economia.gob.mx/procedure/633?l=en · https://ventanillaunica.economia.gob.mx/procedure/632?l=en |
| F9 | Guía ARSH ✔ (002 y versión web de 2020) | ASEA | Oficial | jul-2020 (PDF del 18-nov-2025) | https://www.gob.mx/cms/uploads/attachment/file/1059308/002_GU_A_ARSH.pdf · https://www.gob.mx/cms/uploads/attachment/file/569599/V.Web_GUIA_ARSH_10.08.2020.pdf |
| F10 | Artículo "Actualización de la Guía ARSH" | ASEA | Oficial | ago-2020 | https://www.gob.mx/asea/articulos/actualizacion-de-la-guia-para-la-elaboracion-del-analisis-de-riesgo-para-el-sector-hidrocarburos |
| F11 | "Contenido mínimo recomendado… AR" | ASEA | Oficial | s/f | https://www.gob.mx/asea/articulos/99040 |
| F12 | Ficha ASEA-00-032 (ERA) | CONAMER / ASEA | Oficial (leída vía buscador) | ≤2020 | https://conamer.gob.mx/tramites/FichaPublicaV2/Index/?consulId=8652 · https://www.gob.mx/asea/documentos/asea-00-032 |
| F13 | Acuerdo de plazos ASEA | DOF | Oficial | 26-nov-2020 | https://dof.gob.mx/nota_detalle_popup.php?codigo=5605872 |
| F14 | Manual de Riesgo Ambiental | ASEA | Oficial | oct/nov-2023 | https://www.gob.mx/cms/uploads/attachment/file/876787/MP_Riesgo_Ambiental__07112023_validado.pdf |
| F15 | SASISOPA Expendio y Distribución (página + FAQ) | ASEA | Oficial | s/f | https://www.gob.mx/asea/acciones-y-programas/sasisopa-para-actividades-de-expendio-y-distribucion-al-publico |
| F16 | Guía de conformación SASISOPA Expendio ✔ (003) + previas | ASEA | Oficial | PDF del 18-nov-2025 / 20-jul-2020 | https://www.gob.mx/cms/uploads/attachment/file/1059309/003_GU_A_CONFORMACI_N_SASISOPA_EXPENDIO_SH.PDF · https://www.gob.mx/cms/uploads/attachment/file/565038/V.Web_GU_A_SASISOPA_Com_20.07.2020.pdf |
| F17 | Manual SASISOPA Comercial ✔ | ASEA | Oficial | v2.0 ago-2025 | https://www.gob.mx/cms/uploads/attachment/file/1022149/2025_09_12_MP_SASISOPA_Comercial.pdf |
| F18 | Manual SASISOPA Industrial ✔ (076) | ASEA | Oficial | v02 sep-2024 | https://www.gob.mx/cms/uploads/attachment/file/1059382/076_Manual_de_Procedimientos_de_Conformaci_n_y_Autorizaci_n_de_SASISOPA_Industrial..pdf |
| F19 | Ficha ASEA-01-008 | CONAMER | Oficial (vía buscador) | s/f | https://catalogonacional.gob.mx/FichaTramite?traHomoclave=ASEA-01-008 |
| F20 | DACG SASISOPA Industrial (texto vigente) | ASEA / DOF | Oficial | 2016; mod. 2018 y 2020 | https://www.gob.mx/cms/uploads/attachment/file/552807/DACG_s_SASISOPA_Insdutrial_Texto_Vigente.pdf |
| F21 | Manual Informe SASISOPA (045) | ASEA | Oficial | reciente | https://www.gob.mx/cms/uploads/attachment/file/1059348/045_Manual_de_Procedimientos_Informe_SASISOPA.pdf |
| F22 | Lineamientos de auditores externos | ASEA | Oficial | 2018 | https://www.gob.mx/cms/uploads/attachment/file/460419/lineamientos-auditores-externos-2018.pdf |
| F23 | Nueva DACG de Terceros | ASEA | Oficial | 03-abr-2023 | https://www.gob.mx/cms/uploads/attachment/file/825147/2023.04.03_Nva_DACG_Terceros_-_Versio_n_DOF_con_fecha.pdf |
| F24 | Padrones de terceros | ASEA | Oficial | 03-may-2024 | https://www.gob.mx/cms/uploads/attachment/file/914211/2024-05-03_AUDITORI_AS-EXTERNAS_Padro_nTercero.pdf · https://www.gob.mx/cms/uploads/attachment/file/914222/2024-05-03_SASISOPA-Comercial_Padro_nTerceros.pdf · https://www.gob.mx/cms/uploads/attachment/file/914221/2024-05-03_SASISOPA-INDUSTRIAL_Padro_nTerceros.pdf |
| F26 | Manual de usuario de inscripción OPE 2.0 | ASEA | Oficial | 2025 | https://opeprdstorage.blob.core.windows.net/archivosgenerales/Manual_de_usuario_inscripcion_OPE%20_2.0.pdf |
| F28 | Acuerdo de simplificación ✔ | DOF | Oficial | 05-nov-2025 | https://dof.gob.mx/nota_detalle.php?codigo=5771951&fecha=05/11/2025 |
| F31 | "Unidad de Gestión Industrial SASISOPA" (errores) | ASEA (copia SlideShare) | **Secundaria** | ago-2020 | https://www.slideshare.net/slideshow/unidad-de-gestin-industrial-sasiosopa/250431096 |
| F32 | "Curso MIA" (presentaciones 1 y 6) | SEMARNAT | Oficial | ~2023 | https://www.gob.mx/cms/uploads/attachment/file/863055/1-_Curso_MIA-InstrumentoPol_ticaAmb.pdf · https://www.gob.mx/cms/uploads/attachment/file/863054/6-_Curso_MIA-Riesgo_Ambiental.pdf |
| F33 | Guía MIA-R DGIRA / Guía MIA Regional | SEMARNAT | Oficial | dic-2019 / ene-2022 | https://dsiappsdev.semarnat.gob.mx/formatos/DGIRA/Guia_MIA-R-DIC-2019.pdf · https://www.gob.mx/cms/uploads/attachment/file/698811/Guia_MIA-Regional-enero-2022.pdf |
| F34 | Formato FF-SEMARNAT-118 | SEMARNAT | Oficial | s/f | https://ventanillaunica.economia.gob.mx/media/Formato%20FF-SEMARNAT-118.pdf |
| F35 | Boletín 07/2018: estándares de competencia ASEA–CONOCER | ASEA | Oficial | 26-jun-2018 | https://www.gob.mx/cms/uploads/attachment/file/338835/Boletin__07_ASEA_25062018.pdf |
| F36 | EC1030 | CONOCER | Oficial | 2018 | http://www.conocer.gob.mx/contenido/publicaciones_dof/2018/EC1030.pdf |
| F37 | EC1131.01 / catálogo EC1029 | CONOCER / estandarescompetencia.org | Oficial / **Secundaria** | 2025 / 2026 | https://www.conocer.gob.mx/contenido/publicaciones_dof/2025/segunda/EC1131.01.pdf · https://estandarescompetencia.org/estandar-de-competencia/ec1131/ |
| F38 | EC1794 / EC1796 | CONOCER | Oficial | 2026 | https://www.conocer.gob.mx/contenido/publicaciones_dof/2026/segunda_so/EC1794.pdf · https://www.conocer.gob.mx/contenido/publicaciones_dof/2026/segunda_so/EC1796.pdf |
| F39 | Curso IMP SASISOPA Industrial ✔ / Cursos Especializados 2026 ✔ | IMP | Oficial | 08-may-2026 | https://www.gob.mx/imp/es/articulos/curso-implementacion-del-sasisopa-industrial-425628 · https://www.gob.mx/imp/articulos/cursos-especializados-2026 |
| F40 | Diplomado EIA UNAM-FC, 4ª ed. + nota | UNAM-FC | Oficial (universidad) | 2026 | https://educontinua.fciencias.unam.mx/Pagina2023/diplomados/EvaluacionDelImpactoAmbiental/2026/Ed4.php · https://www.fciencias.unam.mx/noticias/2026/diplomado-evaluacion-impacto-ambiental-unam |
| F41 | Diplomado FES Iztacala | UNAM | Oficial (universidad) | s/f | https://deunam.iztacala.unam.mx/index.php/opcion-a-titulacion/item/ev-impacto |
| F42 | Cursos Phast | DNV | **Secundaria** (comercial) | 2025–2026 | https://dnv.com/training/sa-01-phast-training-8407 · https://dnv.com/training/sa-00-phast-getting-started-e-learning-176922 |
| F43 | CAMEO Training and Events | US EPA | Oficial (extranjera) | vigente | https://epa.gov/cameo/cameo-training-and-events |
| F44 | Cursos HAZOP / LOPA | MCG México | **Secundaria** | 2025–2026 | https://mcgmexico.com/curso/curso-analisis-de-riesgo-hazop · https://mcgmexico.com/curso/curso-analisis-de-capas-de-proteccion-lopa |
| F45 | Curso HAZOP | UTN BA | **Secundaria** | 2026 | https://utnba.centrodeelearning.com/mx/detalle/curso/1480/curso-de-analisis-de-riesgo-operacional-haz-op-s-para-la-industria-del-petroleo-petroquimica-y-gas |
| F46 | Curso con ALOHA (IIAR) | Aprendemas | **Secundaria** | s/f | https://www.aprendemas.com/mx/curso/seguridad-de-procesos-nivel-modulo-iii-evaluacion-de-consecuencias-desarrollo-de-conceptos-uso-de-software-aloha-928358/ |
| F47 | "Tema 4 Materiales peligrosos" | gob.mx (emisor POR CONFIRMAR) | Oficial (alojamiento) | s/f | https://www.gob.mx/cms/uploads/attachment/file/788901/TEMA_4_MATERIALES_PELIGROSOS.pdf |
| F48 | ONEXPO Convention 2026 | Mexico Daily Post | **Secundaria** | 21-feb-2026 | https://mexicodailypost.news/2026/02/21/onexpo-2026-convention-expo-will-once-again-bring-the-sector-together-from-may-12-to-15-in-merida-yucatan |
| F50 | Manual de modificaciones (ASEA-00-039) | ASEA | Oficial | 08-dic-2023 | https://www.gob.mx/cms/uploads/attachment/file/881893/Manual_de_Modificacion_a_proyectos_a_autorizados_de_impacto_ambiental__08.12.2023.pdf |
| F51 | Manual del Informe Preventivo (ASEA-00-041) | ASEA | Oficial | 17-jul-2023 | https://www.gob.mx/cms/uploads/attachment/file/850042/MP_IP_VF_17.07.23.pdf |
| F54 | HAZOP avanzado | Global Safety Solutions | **Secundaria** | s/f | https://gsafetys.com/courses/course.php?id=6 |
| F59 | Diplomado en Derecho Energético (temario) | UNAM-IIJ | Oficial (universidad) | 2026 | https://archivos.juridicas.unam.mx/diplomados/temario/R8XiPkhVmlS0amsWcsiyKSix4XI8E1bbCxuUjSYA.pdf |
| F60 | Reglas Generales de la OPE 2.0 ✔ | DOF | Oficial | 03-jul-2025 | https://dof.gob.mx/nota_detalle.php?codigo=5761866&fecha=03/07/2025 |
| F62 | Guía para la elaboración del PPA del SH (011) ✔ | ASEA | Oficial | PDF del 18-nov-2025 | https://www.gob.mx/cms/uploads/attachment/file/1059317/011_GU_A_PPA_SH.pdf |

---

## 6. POR CONFIRMAR (reducido tras la fase 2)

1. **Fichas CONAMER** (catalogonacional.gob.mx respondió 403): **costos de derechos**, plazos vigentes y formatos de ASEA-00-015-A/B/C, 00-024, 00-032, 01-005/006/007 y 00-021/022. Las homoclaves están verificadas en los manuales; los montos no.
2. Contenido de la **guía del ERA** ("Gu_a_Estudio_de_Riesgo.pdf") citada en la ficha ASEA-00-032. La ASEA indica usar la Guía ARSH para el ERA [F10].
3. Si existen **guías SASISOPA oficiales específicas** para gas LP, gas natural, ductos y almacenamiento. Solo hay guía de **Expendio** + manuales del Industrial. El curso IMP menciona una "Guía para la elaboración de un SASISOPA Industrial" que **no aparece** en la página de guías.
4. **Reformas a las DACG SASISOPA Industrial después de may-2020** (solo se hallaron reformas de 2025 a ductos y expendio simultáneo).
5. **Vigencia en RENEC** de EC1029 y EC1030, y sus costos de certificación.
6. **Costos** del curso IMP y del diplomado UNAM-FC; fechas de 2027.
7. Oferta 2026–27 de **webinars de AMEXHI, AMEGAS, AMEXGAS y ONEXPO**, y la existencia de un **curso propio de la ASEA**.
8. Versión vigente del **Anexo I / FF-ASEA-049** (solicitud SASISOPA).
9. Lista oficial (no de SlideShare) de **causas frecuentes de prevención SASISOPA** [F31].
10. Impacto de la **NOM-023-ASEA-2026** (estaciones de servicio) en el ARSH y el SASISOPA. Tema para el subagente legal.

**Resueltos en la fase 2:**
- Letras de ASEA-00-015 (A, B y C) y 00-024
- Autorización del SASISOPA Industrial = **00-022** (no 00-025)
- OPE 2.0 **opcional**
- El acuerdo de nov-2025 **no** afecta MIA, SASISOPA ni riesgo
- No existe un "plazo de 30-nov-2026" en ese acuerdo
- Fecha de la Guía ARSH = julio 2020
- Índices completos de las guías MIA-P, MIA-R, ARSH y SASISOPA Expendio
- Datos del curso IMP

---

## 7. Versión para escuchar

Sebastian, aquí va lo esencial. La página de guías de la ASEA se actualizó en febrero de dos mil veintiséis y hoy tiene diecisiete guías. Para tu trabajo, las cuatro centrales son estas. La guía de la manifestación de impacto ambiental en modalidad particular y la de modalidad regional; las dos tienen ocho capítulos, desde datos generales hasta pronósticos. La guía del análisis de riesgo del sector hidrocarburos, de julio de dos mil veinte, que también sirve para el estudio de riesgo ambiental. Y la guía para conformar el SASISOPA de expendio al público. Súmale las guías del programa de prevención de accidentes, de capas de protección y de indicadores.

Las claves de trámite ya están confirmadas en los manuales oficiales. Quince A es la particular sin actividad altamente riesgosa, quince C la particular con ella, quince B la regional con ella y veinticuatro la regional sin ella. En el SASISOPA industrial, veintiuno es el registro y veintidós la autorización.

Ahora, las reglas que evitan rechazos. La ASEA te previene una sola vez, dentro de diez días hábiles, y te da al menos cinco para corregir; si no corriges bien, desecha el trámite. Si te pide información adicional en la manifestación, tienes sesenta días hábiles o caduca. Si tu proyecto es altamente riesgoso y no pagas los derechos del estudio de riesgo o no lo entregas en físico y electrónico, te desechan por omisión de pago. Y el nombre del proyecto debe coincidir exactamente en todos los documentos.

La plataforma electrónica de la ASEA es opcional; todavía puedes ingresar en ventanilla. El acuerdo de simplificación de noviembre de dos mil veinticinco no cambió estos trámites.

Para estudiar, empieza por los manuales de evaluación de la ASEA, luego las guías de impacto, riesgo y SASISOPA. Después toma un curso de HAZOP y otro de simulación de consecuencias. Luego el curso del Instituto Mexicano del Petróleo y la certificación CONOCER uno cero tres cero. Al final, el diplomado de impacto ambiental de la UNAM.
