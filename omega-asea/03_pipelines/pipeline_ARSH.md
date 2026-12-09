# Pipeline ARSH / ERA · Análisis de Riesgo del Sector Hidrocarburos y Estudio de Riesgo Ambiental (ASEA)

> Subagente C · Pipeline · corte 9-dic-2026 · independiente de herramienta
> Regla: toda afirmación normativa lleva [F#]. Sin fuente = **POR CONFIRMAR**.
> Limitación: los PDFs oficiales no se pudieron abrir directamente en esta sesión (red bloqueada); las citas provienen de resultados de búsqueda que apuntan a esas URLs. **Abrir y confirmar artículos antes de producción.**

## TL;DR

- **Son dos documentos distintos que O.M.E.G.A. hoy mezcla en el Pilar A** → **ERA** = anexo de la MIA cuando hay actividad altamente riesgosa (homoclave ASEA-00-015-C) [F1 art. 30][F7][F18]; **ARSH** = análisis de riesgo de proceso que sustenta el SASISOPA, el Protocolo de Respuesta a Emergencias y el Programa de Prevención de Accidentes [F16][F32][F29].
- **El ARSH no tiene homoclave propia confirmada**: se entrega integrado a otros trámites (SASISOPA, MIA) → **POR CONFIRMAR** si alguna DACG exige entregarlo como trámite separado.
- **Guía oficial ARSH**: ASEA, 1ª ed. 11-jul-2018, revisión **10-ago-2020** [F16]; además ASEA publicó un "contenido mínimo recomendado" del AR para proyectos [F17].
- **Criterios de radios** (material oficial gob.mx): **alto riesgo 5 kW/m² y 1 psi; amortiguamiento 1.4 kW/m² y 0.5 psi**; tóxicos **IDLH** (alto riesgo) y **TLV** (amortiguamiento); daño a equipo 12.5–37.5 kW/m² y 3–10 psi [F19]. Verificar contra la guía ARSH 2020 [F16].
- **Lo que falta en O.M.E.G.A.**: separar ERA vs. ARSH, motor de escenarios trazable HAZOP→consecuencia→frecuencia→matriz, validación de insumos de modelado, y control de firmas del equipo multidisciplinario.

---

## 1. Entradas

### 1.1 Comunes a ERA y ARSH
| Campo | Tipo | Quién | Fundamento / nota |
|---|---|---|---|
| Datos del regulado y representante legal | texto + PDF | Cliente | [F3 art. 15, 19] |
| Responsable técnico y **equipo multidisciplinario** (nombre, especialidad, cédula, firma) | tabla + PDF | Sebastian | Guía ARSH [F16] (composición exacta **POR CONFIRMAR**) |
| Ubicación: coordenadas, polígono, KML | UTM/geográficas + KML | Cliente / GIS | Datum exigido **POR CONFIRMAR** |
| **Inventario de sustancias**: nombre, CAS, estado físico, cantidad máxima, condiciones (P, T), hoja de datos de seguridad | tabla + PDF (HDS) | Cliente | Comparación contra Listados de actividades altamente riesgosas (DOF 1990/1992) **POR CONFIRMAR** cita |
| **DTI/P&ID**, DFP, balances de materia y energía, plano de localización general (plot plan) | PDF/DWG | Ingeniería del cliente | Indispensable para nodos HAZOP |
| Especificaciones de equipos: volúmenes, diámetros, espesores, presiones de diseño y operación, válvulas de alivio | tabla | Ingeniería | Insumo de fugas |
| Sistemas de seguridad: ESD, detectores gas/fuego, contraincendio, diques, SIS/SIL | tabla + DTI | Ingeniería | Salvaguardas y capas de protección |
| Procedimientos operativos y de mantenimiento | PDF | Cliente | Desviaciones por error humano |
| Historial de incidentes propios y de instalaciones similares | tabla | Cliente + bibliografía | Frecuencias |
| **Meteorología**: velocidad y dirección de viento (rosa de vientos), estabilidad atmosférica, temperatura, humedad | serie de datos con fuente | SMN/estación cercana | Condiciones para ALOHA/PHAST; regla típica: condición más probable + condición desfavorable (1.5 m/s, F) → **POR CONFIRMAR** exigencia ASEA |
| Topografía y rugosidad del terreno | capa | INEGI | Dispersión |
| **Receptores vulnerables**: viviendas, escuelas, hospitales, centros de reunión, otras industrias, cuerpos de agua, ANP, con distancia | capa + tabla | GIS + campo | Instructivos de ERA piden comparar radios con centros de reunión y zonas habitacionales [F18][F30] |
| Densidad de población | número por área | INEGI | Población expuesta |

### 1.2 Solo ERA (anexo MIA)
- Todo lo de la MIA (proyecto, etapas) para consistencia [F18].
- Para ductos: memoria de cálculo de gastos, volúmenes y tiempos de fuga (guía específica de ductos) [F33].

### 1.3 Solo ARSH (instalación en operación o proyecto)
- Etapa (diseño, construcción, operación, cierre) y alcance del ARSH [F16].
- Cambios desde el último ARSH (administración del cambio) → **periodicidad de actualización POR CONFIRMAR** en guía [F16].

---

## 2. Pasos en orden (con metodologías)

| # | Paso | Detalle / metodología |
|---|---|---|
| R0 | **Definir documento y alcance** | ¿ERA para MIA (015-C) o ARSH para SASISOPA/operación? ¿Nivel de detalle? (las guías ERA clásicas tienen niveles/modalidades: análisis de riesgo, ductos terrestres) [F18][F33]. |
| R1 | **Descripción de la instalación y del proceso** | Ubicación, colindancias, proceso, sustancias, condiciones, sistemas de seguridad [F16][F18]. |
| R2 | **Antecedentes de accidentes** | Instalación propia y análogas; bases de datos públicas [F16] (**POR CONFIRMAR** si es apartado obligatorio). |
| R3 | **Identificación de peligros: HAZOP** | Dividir el proceso en **nodos** (por DTI: línea/equipo con intención de diseño). Para cada nodo aplicar **palabras guía** (NO, MÁS, MENOS, INVERSO, ADEMÁS DE, PARTE DE, OTRO QUE) × **parámetros** (flujo, presión, temperatura, nivel, composición) → **desviación** → **causas** → **consecuencias** (sin salvaguardas) → **salvaguardas existentes** (prevención/mitigación) → riesgo → **recomendaciones** con responsable. Metodología conforme a IEC 61882 (estándar técnico, no norma mexicana). Alternativas o complementos aceptados: What-If, FMEA, checklist, LOPA para capas independientes [F16] (lista exacta de métodos aceptados **POR CONFIRMAR**). |
| R4 | **Selección de escenarios** | De HAZOP: escenario **peor caso** (liberación total del mayor inventario) y **caso alterno/más probable** (fuga por orificio, p. ej. 20 % del diámetro o 1"–4") → criterio exacto **POR CONFIRMAR** en guía [F16][F18]. Referencia internacional: EPA RMP define peor caso y alternativos [F27]. |
| R5 | **Análisis de consecuencias (ALOHA / PHAST)** | Por escenario: término fuente (tasa, duración), **dispersión tóxica**, **nube inflamable** (LEL, ½ LEL), **radiación térmica** (charco, dardo, bola de fuego, flamazo), **sobrepresión** (explosión de nube de vapor, BLEVE). Corridas con meteorología de R1. Registrar versión del software, supuestos e insumos (reproducibilidad). |
| R6 | **Radios de afectación** | **Zona de alto riesgo**: 5 kW/m²; 1 psi; IDLH. **Zona de amortiguamiento**: 1.4 kW/m²; 0.5 psi; TLV (TWA 8 h o STEL 15 min). **Daño a equipo / efecto dominó**: 12.5–37.5 kW/m²; 3–10 psi [F19]. Si ALOHA usa AEGL/ERPG/PAC por defecto → **configurar IDLH/TLV** o justificar equivalencia (**POR CONFIRMAR** criterio ASEA vigente [F16]). |
| R7 | **Cruce con vulnerabilidad** | Superponer isopletas sobre receptores (mapa) → listar elementos dentro de cada zona, población expuesta, **interacciones de riesgo** con instalaciones vecinas y efecto dominó [F18][F30]. Salida KML + mapas. |
| R8 | **Análisis de frecuencias** | Frecuencias genéricas de falla (bases reconocidas, p. ej. OGP/IOGP, TNO "Purple Book") o árboles de falla/eventos; LOPA para cuantificar capas [F16] (bases aceptadas **POR CONFIRMAR**). |
| R9 | **Matriz de riesgo y jerarquización** | Frecuencia × consecuencia (personas, ambiente, instalación, producción/imagen) → categoría de tolerabilidad (intolerable / ALARP / tolerable). **Dimensión de la matriz y categorías ASEA POR CONFIRMAR** en guía ARSH [F16]. Todo escenario "intolerable" exige recomendación que lo baje. |
| R10 | **Recomendaciones y medidas** | Ingeniería, administrativas, de respuesta; responsable, fecha; vínculo con PRE y Programa de Prevención de Accidentes [F32]. |
| R11 | **Conclusiones, anexos y firmas** | Memorias de cálculo, reportes de corrida, hojas HAZOP, mapas, protesta del responsable [F2 art. 36] (para ERA). |
| R12 | **Integración** | ERA → expediente MIA 015-C. ARSH → expediente SASISOPA (elemento II) y base del PRE. |

---

## 3. Validaciones por paso (gates)

| Gate | Qué se revisa | Bloquea si… |
|---|---|---|
| G-R0 | Documento correcto (ERA vs ARSH) y guía aplicable citada | Usar guía ERA para un ARSH o viceversa |
| G-R1 | Inventario con HDS por sustancia; cantidades = MIA/SASISOPA | Discrepancia entre documentos |
| G-R3 | Cada nodo cubre todos los parámetros relevantes; ninguna desviación sin causa/consecuencia; salvaguardas **existentes y verificables** (no deseadas); acta de sesión con asistentes y fechas | Salvaguarda inexistente en DTI; nodos sin DTI de referencia |
| G-R4 | Peor caso y caso alterno por sustancia/equipo crítico; criterio de selección escrito | Solo un escenario o escenario no derivado de HAZOP |
| G-R5 | Insumos de modelado trazables (P, T, diámetro, inventario, meteorología con fuente); versión de software; supuestos | Meteorología sin fuente o insumos que no coinciden con ingeniería |
| G-R6 | Umbrales exactos 5 / 1.4 kW/m², 1 / 0.5 psi, IDLH / TLV aplicados y declarados [F19] | Umbral distinto sin justificación |
| G-R7 | Cada receptor dentro de zonas listado con distancia; mapa con escala, norte, datum, fuente | Mapa sin isopletas georreferenciadas o sin receptores |
| G-R9 | Todos los escenarios ubicados en la matriz; intolerables con recomendación | Escenario intolerable sin medida |
| G-R11 | Firmas del equipo; protesta (ERA); consistencia transversal con MIA/SASISOPA | Cualquier faltante |

---

## 4. Salidas

### 4.1 Estructura
- **ARSH**: estructura de la Guía ASEA 10-08-2020 [F16] y "contenido mínimo recomendado" para proyectos [F17]. Los **capítulos 1–10 del Word de O.M.E.G.A. deben mapearse 1:1** contra esa guía → **índice exacto POR CONFIRMAR** (no se pudo abrir el PDF). Bloques mínimos verificables: descripción, identificación de peligros, análisis de consecuencias, frecuencias, jerarquización/matriz, recomendaciones, conclusiones, anexos [F16][F32].
- **ERA (anexo MIA)**: Guía "Estudio de Riesgo, modalidad Análisis de Riesgo" (ASEA) [F18]; ductos terrestres guía propia [F33]. Contenido típico: descripción, antecedentes, identificación de peligros, **radios potenciales de afectación por modelos matemáticos**, interacciones de riesgo, medidas de seguridad, resumen y anexos/memoria técnica de modelaciones [F18][F30].

### 4.2 Anexos
- Hojas de trabajo HAZOP (xlsx) con nodos/desviaciones/causas/consecuencias/salvaguardas/recomendaciones.
- Reportes de corrida ALOHA/PHAST (texto/pdf exportado).
- Mapas de isopletas sobre ortofoto con receptores; **KML** por escenario y zona.
- Matriz de riesgo (xlsx + figura).
- HDS de sustancias, DTI usados (con revisión), meteorología.
- Firmas del equipo, CV/cédulas (**POR CONFIRMAR** exigencia).

### 4.3 Ingreso
- ERA: dentro del expediente MIA ASEA-00-015-C (ventanilla u OPE 2.0) [F7][F13].
- ARSH: dentro del expediente SASISOPA (ver pipeline_SASISOPA.md) [F20].

---

## 5. Trámite

| Dato | ERA | ARSH |
|---|---|---|
| Autoridad | ASEA | ASEA |
| Homoclave | ASEA-00-015-C (vía MIA) [F7] | Sin homoclave propia confirmada → **POR CONFIRMAR** |
| Plazos | Los de la MIA (60 días + ampliación; información adicional suspende) [F1 art. 35 Bis][F2 art. 22] | Los del SASISOPA [F20] |
| Prevención / subsanar | LFPA 17-A (≥ 5 días hábiles) [F3] | LFPA 17-A / DACG [F3][F21] |
| Vigencia | La de la autorización MIA | Actualización por cambios o periodicidad de la guía → **POR CONFIRMAR** |
| Obligaciones posteriores | Condicionantes de riesgo; seguros (lineamientos de seguros ASEA, trámites ASEA-00-034 a 037) [F34]; Programa para la Prevención de Accidentes (LGEEPA art. 147) **POR CONFIRMAR** artículo | Mantener ARSH vigente como insumo del SASISOPA, PRE y PPA [F32] |

---

## 6. Causas de prevención, desechamiento o negativa (riesgo)

- **ERA ausente** cuando hay actividad altamente riesgosa → expediente mal integrado / modalidad equivocada [F1 art. 30][F7].
- **Radios con criterios no reconocidos** o sin declarar → información adicional [F2 art. 22][F19].
- **Modelado no reproducible** (sin memoria técnica de modelaciones) → información adicional [F18].
- **Receptores dentro de zona de alto riesgo sin medidas** → riesgo de negativa por contravenir normas de uso de suelo/ordenamiento [F1 art. 35] (vínculo con POET/PDU).
- **Inconsistencias** de inventario o coordenadas entre ERA, MIA y planos → posible **falsedad** [F1 art. 35].
- **HAZOP sin DTI** o con salvaguardas inexistentes → observación de fondo (práctica, **POR CONFIRMAR** criterio publicado).
- Firmas/protesta faltantes → prevención [F3 art. 17-A][F2 art. 36].

---

## 7. Mapeo O.M.E.G.A.

| Paso | Hoy (roadmap Pilar A) | Estado | Falta |
|---|---|---|---|
| R0 ERA vs ARSH | "ERA/ARSH" como un solo producto | PARCIAL | Dos plantillas con guías distintas |
| R1 descripción | Word caps. 1–10 | PARCIAL | Mapear índice contra guía 2020 |
| R3 HAZOP | Matriz HAZOP xlsx | TIENE | Validación de nodos vs DTI; acta de sesión |
| R4 escenarios | — | FALTA | Regla de selección peor caso/alterno |
| R5 consecuencias | ALOHA | TIENE | Registro de insumos y versión; PHAST para explosión/BLEVE si ALOHA no basta |
| R6 radios | Isopletas | TIENE | Umbrales fijos 5/1.4 kW/m², 1/0.5 psi, IDLH/TLV como configuración bloqueada |
| R7 vulnerabilidad | Cruce isopletas × vulnerabilidad + KML | TIENE | Tabla de receptores con distancia y población |
| R8 frecuencias | — | FALTA | Base de frecuencias genéricas citada |
| R9 matriz de riesgo | — | FALTA (**POR CONFIRMAR** si existe) | Matriz configurable con categorías ASEA |
| R10 recomendaciones | — | PARCIAL | Trazabilidad HAZOP → recomendación → responsable |
| R11–R12 firmas/integración | — | FALTA | Control de firmas; exportar a expediente MIA o SASISOPA |
| Gates | — | FALTA | Motor de consistencia ERA↔MIA↔SASISOPA |

---

## Tabla de fuentes

| F# | Documento | Emisor | Fecha | Artículo/uso | URL |
|---|---|---|---|---|---|
| F1 | LGEEPA | Congreso | vigente (**POR CONFIRMAR** últ. reforma) | arts. 30, 35, 35 Bis | https://www.diputados.gob.mx/LeyesBiblio/pdf/LGEEPA.pdf |
| F2 | Reglamento LGEEPA en materia de EIA | Ejecutivo | DOF 30-05-2000, últ. ref. 31-10-2014 | arts. 22, 36 | https://paot.org.mx/centro/reglamentos/fed/pdf/2019/RGTO_LGEEPA_%20EVAL_IMPACTO_AMB_31_10_2014.pdf |
| F3 | LFPA | Congreso | últ. ref. consultada 18-05-2018 | art. 17-A | https://mley.mx/LFPA/articulo/17-A/ |
| F7 | Ficha ASEA-00-015-C | CONAMER | 2026 | MIA-P con riesgo | https://catalogonacional.gob.mx/FichaTramite/ASEA-00-015-C.html |
| F13 | Reglas OPE 2.0 | ASEA | DOF 03-07-2025 | ingreso | https://hlc.com/es/publications/asea-lanza-ope-20-nueva-era-para-tramites-electronicos-en-el-sector-hidrocarburos |
| F16 | Guía para la elaboración del Análisis de Riesgo para el Sector Hidrocarburos | ASEA | 1ª ed. 11-07-2018; rev. 10-08-2020 | estructura y metodologías ARSH | https://www.gob.mx/cms/uploads/attachment/file/569599/V.Web_GUIA_ARSH_10.08.2020.pdf |
| F17 | Contenido mínimo recomendado del AR para proyectos | ASEA | **POR CONFIRMAR** | contenido mínimo | https://www.gob.mx/asea/articulos/99040 |
| F18 | Guía Estudio de Riesgo, modalidad Análisis de Riesgo | ASEA | **POR CONFIRMAR** | ERA anexo MIA; radios por modelos | https://www.gob.mx/cms/uploads/attachment/file/217544/ASEA-00-015-B_gu_a_estudio_de_riesgo.pdf |
| F19 | Material "Tema 4 Materiales peligrosos" (tabla de criterios) | Gobierno de México (gob.mx) | **POR CONFIRMAR** | 5/1.4 kW/m², 1/0.5 psi, IDLH/TLV, 12.5–37.5 kW/m², 3–10 psi | https://www.gob.mx/cms/uploads/attachment/file/788901/TEMA_4_MATERIALES_PELIGROSOS.pdf |
| F20 | DACG SASISOPA (texto vigente) | ASEA | DOF orig. 2016 (**POR CONFIRMAR** fecha) | ARSH como elemento | https://www.gob.mx/cms/uploads/attachment/file/552807/DACG_s_SASISOPA_Insdutrial_Texto_Vigente.pdf |
| F21 | Acuerdo de modificación DACG SASISOPA | ASEA | **POR CONFIRMAR** | prevención | https://sidof.segob.gob.mx/notas/docFuente/5592736 |
| F27 | RMP Offsite Consequence Analysis, cap. 4 | US EPA | apoyo técnico | 1 psi; 5 kW/m² 40 s | https://archive.epa.gov/emergencies/docs/chem/web/pdf/w-chap-04.pdf |
| F29 | Consultoras (apoyo) | HME | 2025-2026 | ARSH vs ERA vs ER vs PRE | https://consultinghme.com/estudios-de-riesgo-asea-arsh-era-er-pre/ |
| F30 | Guía para la presentación del estudio de riesgo ambiental | SEMARNAT | **POR CONFIRMAR** | radios, receptores | https://biblioteca.semarnat.gob.mx/janium/Documentos/Ciga/libros2009/CG002992.pdf |
| F32 | DACG Protocolo de Respuesta a Emergencias (definición de ARSH) | ASEA | **POR CONFIRMAR** | definición ARSH | https://www.gob.mx/cms/uploads/attachment/file/868482/DACG_PRE_-_TEXTO_VIGENTE.pdf |
| F33 | Guía Estudio de Riesgo, modalidad Ductos Terrestres | ASEA/SEMARNAT | **POR CONFIRMAR** | memoria de fugas | https://www.gob.mx/cms/uploads/attachment/file/121000/Guia_Estudio_de_Riesgo__Ductos_Terrestres_.pdf |
| F34 | Trámites de seguros ASEA (ASEA-00-034 a 037) | ASEA | **POR CONFIRMAR** | seguros RC y daño ambiental | https://www.gob.mx/cms/uploads/attachment/file/389932/ASEA-00-034.pdf |

## POR CONFIRMAR
1. Índice exacto de la Guía ARSH 2020 (para mapear caps. 1–10 de O.M.E.G.A.).
2. Si existe trámite/homoclave para entregar el ARSH de forma independiente.
3. Matriz de riesgo oficial ASEA (dimensión, categorías, criterios de tolerabilidad).
4. Criterio de escenarios (peor caso / alterno / diámetros de fuga) y condiciones meteorológicas exigidas.
5. Si ASEA acepta AEGL/ERPG en lugar de IDLH/TLV para tóxicos.
6. Periodicidad de actualización del ARSH.
7. Fecha y emisor exactos del material de criterios [F19] y de la guía ERA vigente [F18].
8. Bases de frecuencia de falla aceptadas.
