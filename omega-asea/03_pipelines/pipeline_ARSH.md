# Pipeline ARSH / ERA · Análisis de Riesgo del Sector Hidrocarburos y Estudio de Riesgo Ambiental (ASEA)

> Subagente C · Pipeline · corte 9-dic-2026 · independiente de herramienta
> Regla: toda afirmación normativa lleva [F#]. Sin fuente = **POR CONFIRMAR**.
> Verificación: la Guía ARSH 2020, el REIA, la LGEEPA, la DACG SASISOPA y la guía del Estudio de Riesgo se **leyeron en el texto oficial**.

## TL;DR

- **Una sola guía oficial sirve para 3 estudios**: la **Guía ARSH de ASEA (rev. 10-ago-2020)** cubre el **ARSH** (que exige el SASISOPA), el **ER** y el **ERA** (anexo de la MIA, LGEEPA arts. 30 y 147) [F15 §2-3].
- **ARSH ≠ ERA** [F15 Fig. 1]. El ARSH incluye receptores **personal e instalación/producción**, **análisis preliminar de peligros** y **reposicionamiento de escenarios**. El ERA se limita a **población y ambiente**.
- **La guía tiene 10 apartados (5.1–5.10)**. Los **capítulos 1–10 del Word de O.M.E.G.A. deben mapearse 1:1** a ellos (§4) [F15].
- **Criterios fijados por la guía** [F15 §5.4.2.2, Tabla 31]:
  - **Alto riesgo**: 5 kW/m², 1 psi, IDLH.
  - **Amortiguamiento**: 1.4 kW/m², 0.5 psi, TLV (8 h TWA o 15 min STEL).
  - **Daño a equipos**: 12.5–37.5 kW/m² y 3–10 psi.
  - **Escenarios**: peor caso, más probable (**fuga del 20 % del diámetro**) y alternos (20 % y 100 %).
  - **Meteorología**: **1.5 m/s con estabilidad A-B (día) y F (noche)**, salvo que se demuestre otra cosa con 10 años de datos.
  - **Explosión**: TNT con **10 % de la energía**.
- **Matriz de riesgo**: la define el regulado (p. ej. 6×6), con regiones **A No tolerable / B ALARP / C Tolerable** [F15 §5.4.1.4].
- **Actualización del ARSH**: **cada 5 años** o antes, si hay cambios, accidentes o una nueva etapa. Debe hacerlo un **equipo multidisciplinario** [F18 Anexo I, II.3–4]. Para estaciones de servicio, la **NOM-023-ASEA-2026** (vigor 24-05-2027) también exige el ARSH cada 5 años [FUND].
- **El ARSH no tiene homoclave propia** en las listas revisadas: viaja dentro del SASISOPA (elemento II) o como ERA dentro de la MIA → **POR CONFIRMAR** que no exista entrega independiente en otras DACG.

---

## 1. Entradas

| Campo | Tipo | Provee | Fundamento |
|---|---|---|---|
| Etapa del proyecto y **nivel de ingeniería**: diseño → básica extendida como mínimo; construcción → detalle o APC; operación y cierre → APC o as-built | catálogo + docs | Cliente | [F15 §3.1–3.3] |
| Descripción del proyecto, proceso y entorno (incluye ductos, pozos y transporte distinto a ductos) | texto + planos | Cliente / Sebastian | [F15 §5.1–5.3] |
| **Inventario de sustancias**: nombre IUPAC, CAS, CRETI, cantidad, presión, temperatura; propiedades (% mol, LFL, UFL, IDLH, TLV, presión de vapor, densidad) | tabla | Cliente + hojas de datos de seguridad | [F15 formatos del Anexo] |
| DTI/P&ID, DFP, balances, plot plan, especificaciones de equipos, diámetros y longitudes entre válvulas de seccionamiento | PDF/DWG | Ingeniería | Peor caso de tuberías [F15 §5.4.2.2 a] |
| Sistemas de seguridad: ESD, detección de gas y fuego, contraincendio, SIS | tabla | Ingeniería | [F15 §5.8.1] |
| **Meteorología de los últimos 10 años**: temperatura, humedad, velocidad y dirección del viento, presión, inversión térmica | serie con fuente | SMN / estación | [F15 §5.3; §5.4.2.2] |
| Fenómenos naturales: sismo, huracán, inundación, etc. | texto + fuente | Atlas de riesgo | [F15 §5.3, §5.4.1.3] |
| Antecedentes de accidentes e incidentes en proyectos similares | tabla + referencias | Bibliografía | [F15 §5.4.1.2] |
| Frecuencias de falla (base propia de preferencia, o bibliografía) | tabla con fuente | Sebastian | [F15 §5.4.1.4, §5.4.2.1] |
| **Receptores**: población, componentes ambientales, vialidades, industria vecina, con nombre y distancia | capa SIG | GIS | [F15 §5.5–5.6] |
| Equipo multidisciplinario: ingeniería, operación, diseño, proceso, seguridad, ambiente; con capacitación en la metodología | lista + CV | Cliente + consultora | [F18 Anexo I, II.4] |
| Persona que simula, con experiencia en simulación y en el software | CV | Consultora | [F15 §5.4.2.2] |
| Para ERA: datos de la MIA (mismo proyecto, coordenadas y sustancias) | — | Pipeline MIA | [F2 arts. 17-18] |

---

## 2. Pasos en orden

| # | Paso | Detalle y metodología |
|---|---|---|
| R0 | **Definir el estudio** | **ARSH** (SASISOPA o regulación ASEA): guía completa. **ERA** (MIA con actividad altamente riesgosa): guía completa, receptores solo población y ambiente. **ER**: solo 5.1, 5.2, 5.3, 5.4.1.2–4, 5.4.2, 5.5, 5.6, 5.8, 5.9 y 5.10 [F15 §3]. |
| R1 | 5.1 Descripción del proyecto | [F15] |
| R2 | 5.2 Descripción del proceso | [F15] |
| R3 | 5.3 Descripción del entorno | Incluye meteorología de 10 años [F15] |
| R4 | 5.4.1.1 **Análisis preliminar de peligros** | Solo ARSH y ERA [F15 Fig. 1] |
| R5 | 5.4.1.2 Antecedentes de accidentes | [F15] |
| R6 | 5.4.1.3 **Identificación de peligros: HAZOP** u otras | Métodos aceptados (Tabla 26): ¿Qué pasa si?, lista de verificación, **HAZOP**, Muhlbauer, FMEA, FMEAC, confiabilidad humana, LOPA, Bow-Tie, índices Dow y Mond. Se aplican "como establecen las normas o estándares internacionales", con **premisas y criterios justificados** [F15]. **HAZOP**: nodos por DTI → palabras guía × parámetro → desviación → causas → consecuencias → **salvaguardas existentes** → frecuencia y severidad → recomendación (referencia técnica: IEC 61882, no es norma mexicana). |
| R7 | 5.4.1.4 **Jerarquización y matriz de riesgo** | Tablas de frecuencia (Fn…F1, frecuencia/año) y de consecuencia definidas por el regulado y **coherentes con sus criterios de tolerabilidad**. Matrices separadas para personal, población, ambiente e instalación. Regiones **A / B / C**. Listar escenarios de mayor a menor riesgo (Tabla 29) [F15]. |
| R8 | 5.4.2.1 **Análisis de frecuencias** | Obligatorio para escenarios **A** y los **B de interés**; árbol de fallas o de eventos; **citar bases de datos**; anexar hojas de trabajo [F15]. |
| R9 | 5.4.2.2 **Análisis de consecuencias (ALOHA / PHAST)** | Escenarios: **peor caso** por sustancia (mayor recipiente, o tubería de mayor diámetro y longitud entre válvulas), **más probable** (20 % del diámetro) y **alternos** (A y B de interés; 20 % y 100 %, o ruptura total en recipientes). Software **especializado y reconocido, de preferencia con licencia**. Sobrepresión: TNT con 10 % de la energía. Meteorología 1.5 m/s con A-B y F, o datos de 10 años. Anexar **hojas del simulador con entradas y salidas** [F15]. |
| R10 | Zonas (Tabla 31) | **Alto riesgo**: IDLH; 5.0 kW/m²; 1.0 psi (0.070 kg/cm²). **Amortiguamiento**: TLV8h o TLV15min; 1.4 kW/m²; 0.5 psi (0.035 kg/cm²). **Daño a equipos**: 12.5–37.5 kW/m²; 3–10 psi [F15]. Si ALOHA trae AEGL/ERPG por defecto, **cambiar a IDLH y TLV**. |
| R11 | 5.5 **Planos de radios** | Fotomapas o planos a escala **1:50,000 a 1:500**, **doble carta como mínimo**, con puntos de interés por nombre y **firmas de quien elabora, revisa y autoriza**; ejemplos en el Anexo 4 [F15]. Salida extra: KML. |
| R12 | 5.6 **Vulnerabilidad e interacciones de riesgo** | Receptores dentro de las zonas; efecto dominó cuando hay equipos propios o ajenos dentro de las zonas de 12.5–37.5 kW/m² o 3–10 psi [F15]. |
| R13 | 5.7 **Reposicionamiento de escenarios** | Recalcular frecuencia y consecuencia con controles y medidas; llevar todo a **ALARP** (solo ARSH y ERA) [F15]. |
| R14 | 5.8 Sistemas de seguridad, medidas preventivas y recomendaciones técnico-operativas | [F15] |
| R15 | 5.9 Conclusiones · 5.10 Resumen ejecutivo | [F15] |
| R16 | 6. LOPA (si la regulación lo pide) | Documentar en el **Anexo 6** de la guía [F15 §6]. |
| R17 | Integración | **ERA**: dentro del expediente de la MIA. El REIA pide escenarios y medidas, zonas de protección y medidas de seguridad [F2 art. 18]. La guía ER clásica: I escenarios · II zonas de protección · III medidas · IV resumen · V instrumentos [F16]. **ARSH**: elemento II del SASISOPA y base del PRE [F18]. |

---

## 3. Validaciones por paso (gates)

| Gate | Qué se revisa | Bloquea si… |
|---|---|---|
| G-R0 | Tipo de estudio y apartados correctos para ARSH, ER o ERA | Faltan los apartados propios del ARSH (preliminar, reposicionamiento, personal e instalación) |
| G-R1 | Nivel de ingeniería acorde a la etapa | ARSH de operación hecho sin APC o as-built [F15 §3] |
| G-R6 | Cada nodo HAZOP tiene DTI y revisión; premisas escritas; salvaguardas verificables en DTI | Salvaguarda que no existe |
| G-R7 | Tablas de frecuencia y consecuencia con fuente; la matriz y las regiones A/B/C coinciden con los criterios de tolerabilidad | Matriz sin fuentes [F15] |
| G-R8 | Todos los escenarios A tienen análisis de frecuencias con bases citadas | Escenario A sin cuantificar |
| G-R9 | Hay peor caso, más probable (20 %) y alternos para **cada sustancia**; meteorología 1.5 m/s A-B/F o 10 años demostrados; TNT 10 %; se anexan hojas del simulador | Falta cualquiera |
| G-R10 | Umbrales exactamente los de la Tabla 31 | Umbral distinto |
| G-R11 | Escala 1:50,000 a 1:500; doble carta; 3 firmas; receptores con nombre | Plano sin firmas |
| G-R13 | Ningún escenario queda en A después de las medidas | Riesgo A residual |
| G-R17 | Inventario, coordenadas y sustancias iguales en ERA, MIA y SASISOPA | Inconsistencia → posible **falsedad** [F1 art. 35] |
| G-ARSH vigente | Fecha < 5 años y sin cambios posteriores | Vencido [F18 Anexo I, II.3] |

---

## 4. Salidas: estructura oficial y mapeo de los "capítulos 1–10"

| Cap. O.M.E.G.A. | Apartado de la Guía ARSH 2020 [F15] |
|---|---|
| 1 | 5.1 Descripción del proyecto |
| 2 | 5.2 Descripción del proceso |
| 3 | 5.3 Descripción del entorno |
| 4 | 5.4 Análisis y evaluación de riesgos (5.4.1 identificación y jerarquización; 5.4.2 frecuencias y consecuencias) |
| 5 | 5.5 Planos de radios potenciales de afectación |
| 6 | 5.6 Vulnerabilidad e interacciones de riesgo |
| 7 | 5.7 Reposicionamiento de escenarios |
| 8 | 5.8 Sistemas de seguridad y medidas |
| 9 | 5.9 Conclusiones |
| 10 | 5.10 Resumen ejecutivo |
| Anexo | 6. LOPA (Anexo 6), formatos del Anexo 2 (radios) y del Anexo 4 (planos) |

**Anexos de O.M.E.G.A.**: hojas HAZOP (xlsx); matriz de riesgo; hojas del simulador; mapas de isopletas firmados + KML; hojas de datos de seguridad; DTI usados; serie meteorológica; CV del equipo y del simulista.
**Firmas**: planos (elabora, revisa, autoriza) [F15 §5.5]; si es ERA, responsiva bajo protesta [F1 art. 35 Bis 1][F2 art. 36].

---

## 5. Trámite

| Dato | ERA (en la MIA) | ARSH (en el SASISOPA) |
|---|---|---|
| Autoridad | ASEA | ASEA |
| Homoclave | ASEA-00-015-C (particular) / 00-015-B (regional) [F6] | Dentro de ASEA-00-022, ASEA-01-005 o ASEA-01-007 [F8] |
| Plazo | 82 días naturales [F8] | 124 días naturales (industrial) / 82 (expendio y distribución) [F8] |
| Prevención | LFPA 17-A (≥ 5 días hábiles) [F3] | DACG: 10 a 20 días hábiles para prevenir; 10 a 15 días hábiles para subsanar [F18][F19] |
| Vigencia | La de la autorización de la MIA [F2 art. 49] | **5 años** o antes si hay cambios [F18 Anexo I, II.3] |
| Obligaciones | Seguros o garantías por actividad altamente riesgosa [F2 art. 51 fr. III]; **Programa para la Prevención de Accidentes**, trámite **ASEA-00-030** [F1 art. 147][FUND F20] | Mantenerlo actualizado; comunicar resultados al personal [F18 Anexo I, II.5] |

---

## 6. Causas de prevención, desechamiento o negativa (riesgo)

- **ERA ausente** en un proyecto con sustancia del Segundo Listado → homoclave equivocada y expediente incompleto [F1 art. 30][F2 art. 17][F7].
- **Faltan escenarios obligatorios** (peor caso, más probable o alternos) o **meteorología no conforme** → información adicional [F15][F2 art. 22].
- **Umbrales distintos a la Tabla 31** o sin justificar → información adicional [F15].
- **Sin hojas del simulador ni bases de frecuencias** → modelo no reproducible [F15].
- **Planos sin firmas, fuera de escala o sin receptores** [F15 §5.5].
- **Escenarios en región A sin medidas** → en ERA, posible **negativa** por contravenir normas o uso de suelo [F1 art. 35]; en SASISOPA, negativa por no cumplir lineamientos [F18 art. 21 fr. II].
- **ARSH vencido o genérico** → negativa del registro o la autorización del SASISOPA [F18 arts. 12, 21].
- **Inconsistencias entre ERA y MIA** → **falsedad** [F1 art. 35 fr. III c].

---

## 7. Mapeo O.M.E.G.A.

| Paso | Hoy (Pilar A) | Estado | Falta |
|---|---|---|---|
| R0 tipo de estudio | "ERA/ARSH" como un producto | PARCIAL | Selector ARSH / ER / ERA que activa o desactiva apartados (Fig. 1) |
| R1–R3 descripción | Word caps. 1–10 | PARCIAL | Alinear al mapeo de §4; meteorología de 10 años |
| R4–R5 | — | FALTA | Análisis preliminar y antecedentes |
| R6 HAZOP | Matriz HAZOP xlsx | TIENE | Liga nodo ↔ DTI; premisas; validar salvaguardas |
| R7 matriz | — | FALTA | Matriz configurable con regiones A/B/C y tablas de frecuencia y consecuencia con fuente |
| R8 frecuencias | — | FALTA | Base de frecuencias citada; árboles de falla |
| R9 consecuencias | ALOHA | TIENE | Plantilla obligatoria de escenarios (peor caso, 20 %, 100 %); 1.5 m/s A-B/F; TNT 10 % (PHAST u otro si ALOHA no alcanza) |
| R10 zonas | Isopletas | TIENE | Bloquear umbrales de la Tabla 31 (IDLH/TLV, no AEGL) |
| R11 planos | Mapas + KML | TIENE | Escala, doble carta, cajetín con 3 firmas |
| R12 vulnerabilidad | Cruce isopletas × vulnerabilidad | TIENE | Interacciones de riesgo y efecto dominó |
| R13 reposicionamiento | — | FALTA | Recalcular después de las medidas |
| R14–R16 | — | PARCIAL | Recomendaciones trazables; LOPA (Anexo 6) |
| R17 integración | — | FALTA | Exportar a expediente MIA o SASISOPA; alerta de vencimiento a 5 años |

---

## Tabla de fuentes

| F# | Documento | Emisor | Fecha | Artículo/uso | URL |
|---|---|---|---|---|---|
| F1 | LGEEPA | Congreso | últ. ref. DOF 19-01-2026 | arts. 30, 35, 35 Bis 1, 147 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LGEEPA.pdf |
| F2 | Reglamento LGEEPA en materia de EIA | Ejecutivo | últ. ref. DOF 31-10-2014 | arts. 17, 18, 22, 36, 49, 51 | https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LGEEPA_MEIA_311014.pdf |
| F3 | LFPA | Congreso | últ. ref. DOF 14-11-2025 | art. 17-A | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPA.pdf |
| F6 | Trámites en materia de impacto ambiental | ASEA | consulta 09-12-2026 | homoclaves | https://www.gob.mx/asea/documentos/tramites-en-materia-de-impacto-ambiental |
| F7 | Página del trámite ASEA-00-015-C | ASEA | 29-03-2021 | Segundo Listado | https://www.gob.mx/asea/documentos/asea-00-015-c |
| F8 | Acuerdo de tiempos de respuesta ASEA | ASEA | DOF 26-11-2020 | plazos en días naturales | https://sidof.segob.gob.mx/notas/docFuente/5605872 |
| F15 | Guía para la elaboración del Análisis de Riesgo para el Sector Hidrocarburos | ASEA | rev. 10-08-2020 (1ª ed. 2018) | §2-3, Fig. 1, Tablas 26, 27, 30, 31; §5.1–5.10; §6 | https://www.gob.mx/cms/uploads/attachment/file/569599/V.Web_GUIA_ARSH_10.08.2020.pdf |
| F16 | Guía del Estudio de Riesgo, modalidad Análisis de Riesgo | ASEA/SEMARNAT | **POR CONFIRMAR** | índice I–V | https://www.gob.mx/cms/uploads/attachment/file/217544/ASEA-00-015-B_gu_a_estudio_de_riesgo.pdf |
| F17 | "Tema 4 Materiales peligrosos" (curso; confirma la Tabla 31) | material de capacitación en gob.mx | 25-11-2022 | apoyo | https://www.gob.mx/cms/uploads/attachment/file/788901/TEMA_4_MATERIALES_PELIGROSOS.pdf |
| F18 | DACG SASISOPA (régimen industrial), texto vigente | ASEA | DOF 13-05-2016; últ. mod. 04-05-2020 | arts. 12, 21; Anexo I, II.3–II.5 | https://www.gob.mx/cms/uploads/attachment/file/552807/DACG_s_SASISOPA_Insdutrial_Texto_Vigente.pdf |
| F19 | DACG SASISOPA expendio y distribución | ASEA | DOF 16-06-2017 | arts. 9, 29 | https://www.gob.mx/cms/uploads/attachment/file/231626/2017_06_16_MAT_semarnat2a_SASISOPA_Expendio.pdf |
| FUND | omega-asea/01_fundamentos/fundamentos.md (NOM-023-ASEA-2026 DOF 25-11-2026; PPA ASEA-00-030 según la Guía PPA 011 de ASEA) | O.M.E.G.A. | 2026 | verificado ahí | https://www.gob.mx/cms/uploads/attachment/file/1059317/011_GU_A_PPA_SH.pdf |
| F26 | RMP Offsite Consequence Analysis, cap. 4 (referencia técnica) | US EPA | — | contraste de criterios | https://archive.epa.gov/emergencies/docs/chem/web/pdf/w-chap-04.pdf |

## POR CONFIRMAR
1. Si alguna DACG sectorial (ductos, almacenamiento, GNL) exige entregar el ARSH como trámite independiente.
2. Fecha de la guía del Estudio de Riesgo vigente [F16] y si la ASEA la sustituyó por la Guía ARSH para el ERA. La Guía ARSH dice que "puede utilizarse"; no es obligatoria.
3. Si la ASEA acepta AEGL o ERPG como alternativa a IDLH y TLV (la guía no lo prevé).
4. Plazo de resolución del PPA ASEA-00-030 (01_fundamentos también lo marca POR CONFIRMAR).
