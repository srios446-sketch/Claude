# Pipeline MIA · Manifestación de Impacto Ambiental del Sector Hidrocarburos (ASEA)

> Subagente C · Pipeline · corte 9-dic-2026 · independiente de herramienta
> Regla: toda afirmación normativa lleva [F#]. Sin fuente = **POR CONFIRMAR**.
> Verificación: LGEEPA, REIA, LFPA, LFD, guías ASEA, páginas de trámite ASEA y el acuerdo de plazos de 2020 se **leyeron en el texto oficial** (diputados.gob.mx, gob.mx, sidof). catalogonacional.gob.mx **negó el acceso** (Access Denied), por eso las fichas CONAMER no se revisaron.

## TL;DR

- **La MIA de hidrocarburos se tramita ante la ASEA**, con **4 homoclaves**: **ASEA-00-015-A** (particular sin riesgo), **ASEA-00-015-C** (particular con actividad altamente riesgosa), **ASEA-00-024** (regional sin riesgo) y **ASEA-00-015-B** (regional con riesgo) [F6][F8].
- **Plazo de resolución**: la ley dice 60 días [F1 art. 35 Bis][F2 art. 46]. La ASEA lo fijó en **82 días naturales** para las 4 homoclaves (acuerdo DOF 26-nov-2020) [F8]. **Información adicional**: una sola vez, dentro de los 40 días siguientes a integrar el expediente. **Suspende** el plazo hasta 60 días. Si no se entrega, el trámite puede **caducar** [F2 art. 22][F3 art. 60].
- **3 causales de negativa** [F1 art. 35 fr. III]: **contravenir normas** (incluye POET, PDU y ANP), **afectar especies en riesgo** y **falsedad de información**.
- **La guía ASEA vigente tiene 8 capítulos**, igual que el REIA art. 12 [F4][F2]. Exige **shapefile + KML** en **Cónica Conforme de Lambert (WGS84)**, **1 impreso + 4 memorias**, **versión pública testada** y **resumen ≤ 20 cuartillas** [F4 cap. II y VIII].
- **Derechos** (LFD 194-H): particular **$48,338.98 / $96,680.23 / $145,021.50 (texto LFD; **cuota del año POR CONFIRMAR** en Anexo 19 RMF vigente al pagar)**; regional **$63,258.58 / $126,514.87 / $189,771.14**. El nivel sale de la Tabla A (ANP, cambio de uso de suelo forestal, sustancia de alto riesgo) [F9].
- **Lo que le falta a O.M.E.G.A.**: árbol de modalidad y homoclave, vinculación jurídica (cap. III), SIG en Lambert/WGS84, versión pública, generador del expediente y motor de consistencia entre MIA, ERA, planos y solicitud.

---

## 1. Entradas

### 1.1 Promovente y responsable técnico
| Campo | Tipo | Provee | Fundamento |
|---|---|---|---|
| Nombre del proyecto (**idéntico** en solicitud, protesta, capítulos y resumen) | texto | Sebastian + cliente | [F4 I.1.1] |
| Naturaleza del proyecto: actividad del art. 3 fr. XI de la Ley ASEA | catálogo | Sebastian | [F4 I.1.2][F21] |
| Razón social, RFC, domicilio, correo | texto | Cliente | [F2 art. 12 fr. I] |
| Acta constitutiva, poder notarial del representante legal, identificación oficial | PDF | Cliente | [F4 cap. I] |
| Responsable técnico: nombre, RFC, cédula | texto + PDF | Consultora | [F2 art. 12 fr. I] |
| **Carta responsiva bajo protesta de decir verdad**, firmada por **quien elabora y por quien suscribe el trámite** | PDF firmado | Responsable técnico + representante legal | [F1 art. 35 Bis 1][F2 art. 36][F4 cap. I] |

### 1.2 Proyecto
| Campo | Tipo | Provee | Nota |
|---|---|---|---|
| Ubicación: entidad, municipio, dirección | texto | Cliente | [F4 I.1.3] |
| **Polígonos** del área del proyecto (AP), del área de influencia (AI) y del sistema ambiental (SA) | **SHP + KML**, Lambert WGS84 (falso este 2,500,000; paralelos 17°30' y 29°30'; meridiano central 102° W; latitud de origen 12° N). Si no, UTM con datum y zona | GIS | [F4 cap. II, Tabla 5] |
| Superficies temporales y permanentes, con su % | m² | Proyectista | [F4 cap. II] |
| Etapas (preparación, construcción, operación, abandono) y cronograma | tabla | Proyectista | [F2 art. 12 fr. II] |
| **Inventario de sustancias** y cantidades máximas | tabla (sustancia, CAS, kg) | Cliente | Se compara con el **Segundo Listado de actividades altamente riesgosas (DOF 04-05-1992)**. Define si es 015-A o 015-C [F7][F25] |
| Planos, diagramas, insumos, residuos, emisiones, descargas | PDF/DWG | Proyectista | [F2 art. 12 fr. II] |
| Monto de inversión | número | Cliente | Se testa en la versión pública [F4 VIII.1.1] |

### 1.3 Línea base
| Dato | Fuente | Regla |
|---|---|---|
| SA, AI y AP delimitados y justificados | GIS | [F4 cap. IV] |
| Medio abiótico, biótico y socioeconómico | INEGI, CONAGUA, SMN, campo | **El trabajo de campo es imprescindible** [F4 cap. IV] |
| Especies en NOM-059-SEMARNAT | muestreo | Vigencia de la NOM **POR CONFIRMAR** |
| Instrumentos: POET, PDU, ANP | capas oficiales | [F1 art. 35 párr. 2] |
| Análisis de laboratorio (si aplica) | laboratorio **acreditado ante la EMA** | [F4 VIII.1.5] |

### 1.4 Administrativas
- Pago de derechos LFD 194-H: calcular con la Tabla A y la Tabla B [F9].
- Estudio de Riesgo, si hay actividad altamente riesgosa [F1 art. 30][F2 art. 17]. Ver pipeline_ARSH.md.
- Formato de solicitud: **POR CONFIRMAR**. La página del trámite no lo nombra, y los acuerdos de 2025 y 2026 no tocan la MIA [F7][F10][F11]. Las homoclaves y plazos coinciden con 01_fundamentos/fundamentos.md §1.

---

## 2. Pasos en orden

| # | Paso | Detalle y metodología |
|---|---|---|
| P0 | **¿Aplica MIA y qué homoclave?** | Supuestos de LGEEPA art. 28 y REIA art. 5 incisos C y D [F1][F4]. Alternativas: **Informe Preventivo ASEA-00-041**, **Exención ASEA-00-038** y aviso de no requerimiento FF-SEMARNAT-085 [F6]. Va en **modalidad regional** si cae en REIA art. 11: parques industriales, proyectos que alteren cuencas, conjuntos de obras en un plan o región, o impactos acumulativos, sinérgicos o residuales que fragmenten ecosistemas [F2]. ¿Hay sustancia del Segundo Listado arriba de la cantidad de reporte? → 015-C (particular) o 015-B (regional) [F7]. |
| P1 | Captura de insumos | Checklist §1 con fuente y fecha de cada dato. |
| P2 | **Cap. I** Datos generales, regulado y responsable | Incluye la síntesis que se publica en la Gaceta de la ASEA [F4 cap. I][F2 art. 37]. |
| P3 | **Cap. II** Descripción del proyecto | Superficies, SHP y KML, etapas, obras, insumos y residuos [F4 cap. II]. |
| P4 | **Cap. III** Vinculación jurídica y uso de suelo | Cada instrumento con su artículo y cómo cumple el proyecto: LGEEPA, REIA, Ley ASEA, LSH 2025, NOM-ASEA, NOM-059, POET (UGA y criterios), PDU y ANP [F2 art. 12 fr. III][F4 cap. III]. |
| P5 | **Cap. IV** Sistema ambiental y problemática | Delimitación del SA, caracterización con trabajo de campo y cartografía con escala, norte, fuente y fecha [F4 cap. IV]. |
| P6 | **Cap. V** Identificación y evaluación de impactos | La guía deja **elegir la metodología justificándola**. Cita como la más usada la **matriz de Leopold (1971)** y menciona redes, superposición de cartas y K-sim. Aclara que esas técnicas **no filtran por sí solas** los impactos significativos, así que hay que caracterizarlos y valorarlos después [F4 V.1.1–V.2]. Recomendación: Leopold para cribar y **Conesa** (guía citada en la bibliografía de F4) para valorar la importancia. Incluye acumulativos y residuales. |
| P7 | **Cap. VI** Medidas preventivas y de mitigación + **Programa de Vigilancia Ambiental** | El PVA es obligatorio en la guía (VI.4, Tabla 2) [F4]. |
| P8 | **Cap. VII** Pronósticos y alternativas | Escenarios sin proyecto, con proyecto y con proyecto más medidas [F2 art. 12 fr. VII]. |
| P9 | **Cap. VIII** Instrumentos metodológicos | Cartografía georreferenciada; planos con título, clave, fecha, escala, grillas y **nombre y firma de quien elabora, revisa y autoriza**; álbum fotográfico con plano de tomas; memorias de consultas; documentos legales [F4 VIII.1.2–VIII.1.5]. |
| P10 | Estudio de Riesgo (015-C / 015-B) | Ver pipeline_ARSH.md, variante ERA [F2 arts. 17-18][F16]. |
| P11 | **Resumen ejecutivo ≤ 20 cuartillas** (Word, PDF y físico) | [F4 VIII.1.1] |
| P12 | **Versión pública** | Testar datos personales de terceros, patrimonio y monto de inversión, y **coordenadas** [F4 VIII.1.1]. Si se pide reserva de información industrial o comercial, hay que identificarla [F1 art. 34][F2 art. 38]. |
| P13 | Expediente | **1 MIA impresa por ambos lados + 4 memorias** (Word y PDF) + versión pública + resumen + pago + legales. Todo en español o con traducción [F4 VIII.1.1]. Nota: el REIA art. 19 todavía dice "disquete y 4 tantos impresos". En la práctica manda la guía [F2][F4]. |
| P14 | QA "cero rechazo" | Gates §3 + causas_rechazo.md. |
| P15 | Ingreso | **Área de Atención al Regulado de la ASEA**, Blvd. Adolfo Ruiz Cortines 4209, Tlalpan. Recepción de lunes a viernes de 9:30 a 15:00 [F7]. Alternativa: **OPE 2.0** (Reglas DOF 03-07-2025, uso optativo; secundaria) [F14]. Que la MIA esté habilitada en OPE: **POR CONFIRMAR**. |
| P16 | Seguimiento | Integración del expediente (10 días) → Gaceta semanal → posible consulta pública → posible información adicional → resolución [F2 arts. 21, 22, 37, 40, 41][F1 art. 34]. |
| P17 | Post-resolución | Condicionantes, avisos de inicio y conclusión, cambio de titular (ASEA-00-017), modificaciones (FF-SEMARNAT-086) [F2 arts. 48-49][F6]. |

### Diferencias de la MIA **regional** (ASEA-00-024 / 00-015-B)
- **Contenido** [F2 art. 13][F5]: **sistema ambiental regional** con tendencias de desarrollo y deterioro de la región; impactos **acumulativos y residuales** del SAR; **estrategias** (no solo medidas) de prevención y mitigación; **pronósticos regionales**; vinculación con **instrumentos de planeación**.
- **La guía regional también tiene 8 capítulos** [F5].
- **Derechos más altos** (LFD 194-H fr. III) [F9]. **Mismo plazo**: 82 días naturales [F8].

---

## 3. Validaciones por paso (gates)

| Gate | Qué se revisa | Bloquea si… |
|---|---|---|
| G0 | Homoclave justificada: ¿regional por art. 11? ¿Sustancia del Segundo Listado? | Inventario faltante o modalidad sin fundamento → riesgo de **expediente mal integrado** |
| G1 | Poder vigente, identificación, RFC; nombre del proyecto **idéntico** en todo | Una diferencia en el nombre [F4 I.1.1] |
| G2 | SHP y KML abren, están en Lambert WGS84, cierran el polígono y coinciden con planos y superficies | Polígonos que no casan |
| G3 | Cap. III: cada UGA, PDU y ANP analizado con capa oficial y fecha | Incompatibilidad → **negativa** [F1 art. 35 fr. III a] |
| G4 | Trabajo de campo documentado (fechas, esfuerzo, coordenadas); especies NOM-059 con medida | Línea base solo bibliográfica [F4 cap. IV] |
| G5 | Metodología de impactos **justificada**; matriz sin celdas vacías; impactos significativos caracterizados | Matriz sin criterios [F4 V.1.1] |
| G6 | Cada impacto significativo tiene medida, indicador, responsable y lugar en el PVA | Medida genérica |
| G7 | Sustancias, cantidades y coordenadas iguales en MIA y ERA | Inconsistencia → **falsedad** [F1 art. 35 fr. III c] |
| G8 | Planos con firmas (elabora, revisa, autoriza); responsiva firmada por elaborador **y** suscriptor; pago con la cuota del año en curso | Cualquier faltante → **prevención** [F3 art. 17-A] |
| G9 | Versión pública testada; resumen ≤ 20 cuartillas; 1 impreso + 4 memorias | Formato incompleto |

---

## 4. Salidas

- **8 capítulos** (REIA art. 12 / guía ASEA) [F2][F4]: I Datos generales · II Descripción del proyecto · III Vinculación jurídica y uso de suelo · IV Sistema ambiental y problemática · V Identificación, descripción y evaluación de impactos · VI Medidas preventivas y de mitigación (con PVA) · VII Pronósticos y alternativas · VIII Instrumentos metodológicos.
- **Anexos**: SHP y KML, planos firmados, álbum fotográfico con plano de tomas, memorias de consulta, laboratorios EMA, documentos legales, ERA (si aplica), matrices en xlsx.
- **Entregables físicos y digitales**: 1 impreso a doble cara + 4 memorias (Word y PDF) + versión pública + resumen ≤ 20 cuartillas (Word, PDF y físico) [F4].
- **Firmas**: representante legal; responsable técnico; responsiva firmada por ambos; planos con elabora, revisa y autoriza [F4][F2 art. 36].
- **Pago**: derechos LFD 194-H [F9]. La página del trámite muestra montos de 2023; usar la LFD vigente [F7][F9].
- **Ingreso**: ventanilla del Área de Atención al Regulado [F7] u OPE 2.0 (**POR CONFIRMAR** si está habilitada para la MIA) [F14].

---

## 5. Trámite

| Dato | Valor | Fuente |
|---|---|---|
| Autoridad | ASEA ("Agencia de Seguridad, Energía y Ambiente") | [F6] |
| Homoclaves | 015-A, 015-C, 024, 015-B; informe preventivo 041; exención 038; cambio de titular 017 | [F6][F8] |
| Integración del expediente | ≤ 10 días | [F1 art. 35][F2 art. 21] |
| Gaceta | Listado semanal de MIA recibidas | [F2 art. 37] |
| Consulta pública | Cualquier persona de la comunidad la pide **dentro de 10 días** desde la publicación del listado. La ASEA decide en 5 días. Si la abre, el promovente publica un **extracto en un periódico** en ≤ 5 días; si no lo publica, el plazo se suspende y puede caducar. Hay 20 días para observaciones. Reunión pública si hay riesgo grave | [F2 arts. 40-41][F1 art. 34] |
| Información adicional | Una sola vez, dentro de 40 días tras la integración; suspende el plazo **≤ 60 días**; si no se entrega → **caducidad** | [F2 art. 22][F1 art. 35 Bis][F3 art. 60] |
| Resolución | **82 días naturales** (ley: 60 días; ampliable una sola vez hasta 60 más, avisando en los primeros 40 días) | [F8][F1 art. 35 Bis][F2 art. 46] |
| Sentidos | Autoriza · autoriza condicionada (total o parcial) · niega | [F1 art. 35][F2 art. 45] |
| Prevención por requisitos | En el primer tercio del plazo; ≥ 5 días hábiles para subsanar; si no se subsana → **desechamiento**; si la autoridad previene tarde, ya no puede desechar por incompleto | [F3 art. 17-A] |
| Vigencia | **No excede el tiempo propuesto para ejecutar** la obra (definir bien las etapas en el cap. II) | [F2 art. 49] |
| Seguros o garantías | Exigibles si hay riesgo de daño grave; **es el caso de las actividades altamente riesgosas** (fr. III) | [F1 art. 35][F2 art. 51] |
| Obligaciones posteriores | Cumplir condicionantes por etapa, **avisos de inicio y conclusión**, aviso de cambio de titular; informes según la resolución | [F2 arts. 47-49][F6] |

---

## 6. Causas de prevención, desechamiento o negativa

| Tipo | Causa | Fundamento |
|---|---|---|
| Prevención | Falta poder, identificación, pago, responsiva o resumen; formato digital incompleto | [F3 art. 17-A][F4][F2 art. 17] |
| Desechamiento | No desahogar la prevención en el plazo | [F3 art. 17-A] |
| Información adicional | Insuficiencias que impiden evaluar: SA mal delimitado, línea base sin campo, metodología no justificada, medidas genéricas, inconsistencias | [F2 art. 22][F4] |
| Caducidad | No entregar la información adicional en 60 días; no publicar el extracto en la consulta pública | [F2 arts. 22, 41][F3 art. 60] |
| Negativa a) | Contravenir LGEEPA, reglamentos, NOM, POET, PDU o ANP | [F1 art. 35 fr. III a; párr. 2] |
| Negativa b) | Propiciar que especies se declaren amenazadas o en peligro, o afectarlas | [F1 art. 35 fr. III b] |
| Negativa c) | **Falsedad** sobre los impactos; además, el responsable es sancionado | [F1 art. 35 fr. III c][F2 art. 36] |

---

## 7. Mapeo O.M.E.G.A.

| Paso | Hoy (Pilar B) | Estado | Falta |
|---|---|---|---|
| P0 homoclave | — | FALTA | Árbol de decisión con REIA art. 11 y Segundo Listado |
| P1 insumos | — | FALTA | Formulario tipado con fuente y fecha |
| P2–P3 caps. I–II | Word MIA | PARCIAL | Plantilla con los 8 capítulos de la guía ASEA; exportar SHP y KML en Lambert |
| P4 cap. III | — | FALTA | Base de instrumentos citables (POET por UGA, NOM, LSH) |
| P5 cap. IV | — | FALTA | Ingesta de capas oficiales y registro de campo |
| P6 cap. V | Matriz de Leopold | TIENE | Valoración Conesa y justificación metodológica |
| P7 cap. VI | Programa de mitigación | TIENE | PVA con la estructura de la Tabla 2 de la guía |
| P8–P9 | — | FALTA | Escenarios; cajetín de planos con 3 firmas; álbum fotográfico |
| P10 ERA | Pilar A | PARCIAL | Ver pipeline_ARSH |
| P11–P13 resumen, versión pública, expediente | — | FALTA | Generador de resumen ≤ 20 cuartillas, testado automático, paquete de 4 memorias |
| P15–P17 ingreso y seguimiento | — | FALTA | Calendario (82 días naturales, 40/60 días, consulta pública) y control de condicionantes |
| Gates | — | FALTA | Motor de consistencia transversal |

---

## Tabla de fuentes

| F# | Documento | Emisor | Fecha | Artículo/uso | URL |
|---|---|---|---|---|---|
| F1 | LGEEPA (texto vigente) | Congreso / Cámara de Diputados | últ. reforma DOF 19-01-2026 | arts. 28, 30, 34, 35, 35 Bis, 35 Bis 1 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LGEEPA.pdf |
| F2 | Reglamento LGEEPA en materia de EIA | Ejecutivo Federal | DOF 30-05-2000; últ. ref. 31-10-2014 | arts. 5, 11, 12, 13, 17, 19, 21, 22, 36, 37, 38, 40, 41, 45, 46, 47, 48, 49, 51 | https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LGEEPA_MEIA_311014.pdf |
| F3 | Ley Federal de Procedimiento Administrativo | Congreso | últ. reforma DOF 14-11-2025 | arts. 17-A, 60 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPA.pdf |
| F4 | Guía para la presentación de la MIA del Sector Hidrocarburos, modalidad Particular | ASEA | sin fecha en el documento (**POR CONFIRMAR**) | caps. I–VIII; Tabla 5 (Lambert); VIII.1 entregables | https://www.gob.mx/cms/uploads/attachment/file/1059319/014_GU_A_MIA_SH_PARTICULAR.pdf |
| F5 | Guía MIA modalidad Regional sector hidrocarburos (Guía 015) | ASEA | metadatos PDF 18-11-2025 (fecha impresa POR CONFIRMAR) | caps. I–VIII | https://www.gob.mx/cms/uploads/attachment/file/1059321/015_GU_A_MIA_SH_REGIONAL.pdf |
| F6 | Trámites en materia de impacto ambiental | ASEA | página de 07-09-2017, consultada 09-12-2026 | lista de homoclaves | https://www.gob.mx/asea/documentos/tramites-en-materia-de-impacto-ambiental |
| F7 | Ficha ASEA-00-015-C (página del trámite) | ASEA | 29-03-2021 | Segundo Listado, ventanilla, horario, montos 2023 | https://www.gob.mx/asea/documentos/asea-00-015-c |
| F8 | Acuerdo que simplifica los tiempos de respuesta de trámites ASEA | ASEA | DOF 26-11-2020 (firmado 11-11-2020) | 015-A/B/C y 024: de 60 días hábiles a **82 días naturales** | https://sidof.segob.gob.mx/notas/docFuente/5605872 |
| F9 | Ley Federal de Derechos | Congreso | últ. ref. DOF 13-11-2026; cuotas según Anexo 19 de la RMF vigente al pagar | art. 194-H, Tablas A y B | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFD.pdf |
| F10 | Acuerdo de simplificación ASEA (formatos de pozos; elimina los informes SASISOPA ASEA-00-026, -028 y -029; ver 01_fundamentos F10) | ASEA | DOF 02-11-2026 | no toca la MIA | https://www.gob.mx/asea/articulos/se-publica-el-acuerdo-por-el-que-se-establecen-acciones-de-simplificacion-para-tramites-que-se-realizan-ante-la-asea |
| F11 | Acuerdo de simplificación ASEA (licencias de estaciones, LAU, 02-008/009-D) | ASEA | 2025 (fecha DOF **POR CONFIRMAR**; despachos dicen 05-11-2025) | no toca MIA | https://sidof.segob.gob.mx/notas/docFuente/5771951 |
| F12 | Acuerdo de simplificación de impacto ambiental de **SEMARNAT** (no aplica a la ASEA) | SEMARNAT | DOF 01-04-2026 | contraste | https://dof.gob.mx/nota_detalle.php?codigo=5783845&fecha=01%2F04%2F2026 |
| F14 | Reglas Generales OPE 2.0 (fuente secundaria) | ASEA | DOF 03-07-2025 | ingreso electrónico optativo | https://hlc.com/es/publications/asea-lanza-ope-20-nueva-era-para-tramites-electronicos-en-el-sector-hidrocarburos |
| F16 | Guía del Estudio de Riesgo, modalidad Análisis de Riesgo | ASEA/SEMARNAT | **POR CONFIRMAR** | ERA | https://www.gob.mx/cms/uploads/attachment/file/217544/ASEA-00-015-B_gu_a_estudio_de_riesgo.pdf |
| F21 | Ley de la ASEA | Congreso | últ. ref. DOF 11-05-2022 | art. 3 fr. XI | https://www.diputados.gob.mx/LeyesBiblio/ |
| F22 | Ley del Sector Hidrocarburos (abroga la Ley de Hidrocarburos) | Congreso | DOF 18-03-2025 | marco sectorial; CNE | https://www.diputados.gob.mx/LeyesBiblio/ref/lsh.htm |
| F25 | Segundo Listado de Actividades Altamente Riesgosas | SEDUE/SEGOB | DOF 04-05-1992 | cantidades de reporte | http://www.dof.gob.mx/nota_detalle.php?codigo=4664066&fecha=04/05/1992 |

## POR CONFIRMAR
1. Formato oficial de solicitud de la MIA ASEA (FF) vigente y si se presenta escrito libre.
2. Si las homoclaves 015-A/B/C y 024 están habilitadas en OPE 2.0.
3. Fecha de emisión de las guías MIA-P y MIA-R (los PDFs no la traen).
4. Si el acuerdo de 2020 (82 días naturales) sigue vigente frente a acuerdos posteriores; la ficha CONAMER no se pudo abrir.
5. Cuotas LFD para 2027: la reforma DOF 13-11-2026 puede actualizarlas desde el 1-ene-2027.
6. Vigencia de la NOM-059-SEMARNAT y su lista de especies.
7. Fecha DOF exacta del acuerdo de simplificación ASEA de 2025.
