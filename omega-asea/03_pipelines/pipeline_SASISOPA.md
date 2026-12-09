# Pipeline SASISOPA · Sistema de Administración de Seguridad Industrial, Seguridad Operativa y Protección al Medio Ambiente (ASEA)

> Subagente C · Pipeline · corte 9-dic-2026 · independiente de herramienta
> Regla: toda afirmación normativa lleva [F#]. Sin fuente = **POR CONFIRMAR**.
> Verificación: la Ley ASEA art. 13, la DACG industrial (texto vigente 2020), la DACG de expendio (DOF 2017) y el acuerdo de plazos 2020 se **leyeron en el texto oficial**.

## TL;DR

- **Hay dos regímenes. Decidir primero cuál aplica:**
  - **Industrial**: exploración y extracción; petróleo; gas natural (proceso, transporte, almacenamiento, distribución); almacenamiento de GLP y petrolíferos; transporte y distribución de **alto riesgo**; ductos petroquímicos [F18 art. 2]. Son **dos trámites**: Registro de la Conformación (**ASEA-00-021**, FF-ASEA-048, antes de construir) y Autorización de la Implementación (**ASEA-00-022**, FF-ASEA-044, antes de operar) [F18 arts. 7, 8, 15, 17][F8][FUND §3].
  - **Expendio y distribución** (estaciones de servicio, gas LP, gas natural): **ASEA-01-005** (expendio: registro + autorización en un trámite), **ASEA-01-006** (constancia de conformación + CURR, distribución) y **ASEA-01-007** (autorización por proyecto, distribución) [F19 arts. 8, 16][F8][FUND §3].
- **Plazos**:
  - **Industrial**: prevención ≤ 20 días hábiles y 15 para subsanar; admisión ≤ 20; observaciones ≤ 50 días hábiles y **30 para atenderlas**; resolución **90 días hábiles**, que la ASEA fijó en **124 días naturales** [F18 arts. 18-20][F8].
  - **Expendio**: prevención 10 + 10; observaciones 40 + 30; resolución **60 días hábiles → 82 días naturales** [F19 arts. 9-11][F8].
- **Los 18 elementos están en la Ley ASEA art. 13** [F21]. La DACG los desarrolla en el **Anexo I (17 apartados)**. El informe de desempeño (fr. XVIII) se cumple con el **informe anual del primer trimestre** [F18 art. 29 BIS][F19 art. 37].
- **Requisitos que más tumban el trámite**: **Documento puente** (Anexo II), **Dictamen de un Tercero Autorizado**, **Programa de Implementación de ≤ 2 años firmado** y **permiso de la CRE/SENER** (ahora **CNE**) [F18 arts. 8, 17][F19 art. 8][F22].
- **Causa de negativa expresa**: el sistema **no es acorde con la normativa aplicable y las mejores prácticas**, o no se atienden las observaciones [F18 arts. 12, 21][F19 art. 12]. Un paquete genérico con solo el logo cambiado cae aquí.

---

## 1. Entradas

### 1.1 Administrativas (régimen industrial: arts. 8 y 17; expendio: art. 8)
| Campo | Tipo | Provee | Fundamento |
|---|---|---|---|
| Formato **FF-ASEA-048** (registro) y **FF-ASEA-044** (autorización); en expendio, formato del Anexo I | PDF firmado | Sebastian + representante legal | [F18 arts. 8 fr. I, 17 fr. I][F19 art. 8 fr. I] |
| Acta constitutiva y poder notarial (copia certificada); identificación oficial; RFC | PDF | Cliente | [F18 art. 8 fr. VI–IX][F19 art. 8 fr. VII–X] |
| **Permiso** de la actividad con todos sus anexos (antes CRE o SENER; con la LSH 2025, **CNE** o SENER) | PDF | Cliente | [F18 art. 17 fr. X][F19 art. 8 fr. V][F22] |
| Comprobante de pago del **aprovechamiento** | PDF | Cliente | [F18 arts. 8 fr. X, 17 fr. IX]. Monto **POR CONFIRMAR** |
| Datos de las personas del **área responsable** del sistema | tabla | Cliente | [F18 arts. 8 fr. V, 17 fr. IV] |
| **CURR** y número de registro (para pedir la autorización) | texto | ASEA (registro previo) | [F18 art. 17 fr. VIII] |
| **Dictamen del Tercero Autorizado** con su soporte | PDF | Tercero autorizado | [F18 art. 8 fr. IV][F19 art. 8 fr. III] |

### 1.2 Técnicas (para personalizar, no solo poner el logo)
| Dato | Uso (elemento, Ley art. 13) |
|---|---|
| Organigrama, puestos, turnos, responsables | VI funciones; VII capacitación |
| Procesos, equipos críticos, tanques, ductos y capacidades | II integridad; VIII control de actividades |
| **ARSH vigente (< 5 años)** | III riesgos [F18 Anexo I, II.3] |
| Aspectos ambientales (residuos, emisiones, descargas) | III |
| Matriz de requisitos legales (NOM-ASEA, NOM-STPS, LGEEPA, locales) | XVI aspectos legales |
| Contratistas críticos | XI contratistas |
| Programa de mantenimiento e inspección | II, VIII |
| Protocolo de respuesta a emergencias, brigadas y simulacros | XII emergencias |
| Historial de incidentes | XIII investigación |
| Indicadores y metas | V objetivos; XVIII informe |
| Nombre, logo y datos de encabezado | plantillas docxtpl |

---

## 2. Pasos en orden

| # | Paso | Detalle |
|---|---|---|
| S0 | **Régimen y trámite** | ¿Industrial (art. 2 DACG 2016) o expendio y distribución (DACG 2017)? ¿Registro, autorización, ambos, o modificación (**ASEA-01-008**)? [F18][F19][F8] |
| S1 | Diagnóstico de brechas por elemento | Checklist de §2.1 contra la evidencia existente. |
| S2 | **ARSH** | Pipeline ARSH. Actualizar cada 5 años o ante cambios; equipo multidisciplinario [F18 Anexo I, II.3–II.4]. |
| S3 | **Conformar los documentos del sistema** | Los 18 elementos (§2.1) con el contenido del **Anexo I (industrial)** o del **Anexo II columna A (expendio)** [F18][F19 art. 8 fr. II]. |
| S4 | **Documento puente** (Anexo II, industrial) | Tabla elemento o requisito → documento del regulado → sección [F18 art. 8 fr. III]. |
| S5 | **Dictamen de conformación** por un Tercero Autorizado | [F18 art. 8 fr. IV][F19 art. 8 fr. III]. Que la modificación de 2018 haya quitado este requisito en expendio: **POR CONFIRMAR**. |
| S6 | Solicitud de **Registro** (industrial; antes de construir) | FF-ASEA-048 → constancia y **CURR** [F18 arts. 7-8, 12]. |
| S7 | **Programa de Implementación** (≤ 2 años, firmado por el representante legal; Anexos III y IV-B) | [F18 art. 17 fr. II][F19 art. 27] |
| S8 | Solicitud de **Autorización** (antes de operar) | FF-ASEA-044 [F18 arts. 15, 17]; en expendio, registro y autorización en un solo trámite y un registro para varios permisos del mismo titular [F19 arts. 15-16]. |
| S9 | **Ingreso** | En línea (medios que establezca la ASEA) o presencial: original y copia, en español, con versión digital [F18 art. 6]. OPE 2.0 [F14]. |
| S10 | Prevención y observaciones | Responder punto por punto dentro del plazo (§5). |
| S11 | Implementación | La DACG pide informes **semestrales** del programa [F18 art. 29][F19 art. 36], pero el **Acuerdo DOF 02-11-2026 eliminó su presentación (ASEA-00-026)**. Se ejecuta y se conserva la evidencia; no se entrega [FUND F10]. |
| S12 | Operación | **Informe anual de desempeño (ASEA-00-027), primer trimestre, formato FF-ASEA-061** [F18 art. 29 BIS][F19 art. 37][FUND F10]. **Auditoría externa cada 2 años: sigue siendo obligatoria** [F18 art. 30][F19 art. 38]. Desde el 02-11-2026 **ya no se presentan** el informe de resultados (ASEA-00-029) ni los semestrales de hallazgos (ASEA-00-028) [FUND F10]. Avisos de modificación (ASEA-00-025) y de no ejecución (art. 28 BIS) [F18][FUND §3]. |

### 2.1 Los 18 elementos (Ley ASEA art. 13) [F21] → apartado de la DACG [F18 Anexo I]
| Ley art. 13 | Elemento | DACG Anexo I | Evidencia mínima |
|---|---|---|---|
| I | Política | I Política | Firmada por la alta dirección [F18 Anexo I, I.1.1] |
| II | Integridad física y operativa | XI Integridad mecánica y aseguramiento de la calidad | Programa de inspección y mantenimiento |
| III | Identificación de riesgos, análisis, evaluación, consecuencias | II Identificación de peligros y análisis de riesgos | **ARSH** + aspectos ambientales |
| IV | Mejores prácticas y estándares | IX | Lista de estándares adoptados |
| V | Objetivos, metas e indicadores | IV | Tabla con línea base y meta |
| VI | Funciones y responsabilidades | V | Organigrama, descripciones de puesto |
| VII | Plan de capacitación | VI Competencia, capacitación y entrenamiento | Diagnóstico de necesidades, programa, constancias |
| VIII | Control de actividades y procesos | X | Procedimientos, permisos de trabajo, administración del cambio |
| IX | Comunicación, difusión y consulta | VII | Procedimiento + registros |
| X | Control de documentos | VIII Control de documentos y registros | Lista maestra |
| XI | Contratistas | XII Seguridad de contratistas | Criterios de selección y supervisión |
| XII | Prevención de accidentes y atención de emergencias | XIII Preparación y respuesta a emergencias | Protocolo y simulacros |
| XIII | Registro e investigación de incidentes | XVI | Procedimiento de causa raíz |
| XIV | Monitoreo, verificación y evaluación | XIV | Indicadores, inspecciones |
| XV | Auditorías internas y externas | XV | Programa de auditoría |
| XVI | Aspectos legales y normativos | III Requisitos legales | Matriz legal con evaluación de cumplimiento |
| XVII | Revisión de resultados | XVII | Minuta de revisión por la dirección |
| XVIII | Informe periódico de desempeño | (art. 29 BIS + Anexo V) | Informe anual |

---

## 3. Validaciones por paso (gates)

| Gate | Qué se revisa | Bloquea si… |
|---|---|---|
| G-S0 | Régimen, trámite y formato correctos | FF-ASEA-044 sin registro o CURR previos (industrial) |
| G-S2 | ARSH de **esta** instalación, < 5 años, hecho por un equipo multidisciplinario | Genérico o vencido [F18 Anexo I, II.3–4] |
| G-S3 | 18 elementos con documento **y** evidencia; **sin placeholders** (`{{ }}`, "XXXX"), sin datos de otro cliente; misma razón social, dirección y permiso en todo | Un solo residuo de plantilla |
| G-S4 | Documento puente cubre el 100 % del Anexo I | Requisito sin referencia |
| G-S5 | Dictamen del tercero vigente y del mismo sistema y versión | Dictamen de otra versión |
| G-S7 | Programa ≤ 2 años, firmado por el representante legal | Más de 2 años o sin firma [F18 art. 17 fr. II] |
| G-S8 | Permiso con todos sus anexos; CURR; pago; identificación; poder | Faltante → prevención [F18 art. 18] |
| G-S10 | Cada observación con respuesta y página de referencia, dentro de los 30 días hábiles | Respuesta genérica o tardía → negativa [F18 art. 21 fr. II] |

---

## 4. Salidas

- **Paquete documental**: manual del sistema y procedimientos, formatos y registros por elemento, personalizados.
- **Documento puente** (Anexo II, industrial) [F18].
- **ARSH** [F15].
- **Dictamen del Tercero Autorizado** [F18][F19].
- **Programa de Implementación** firmado (≤ 2 años) [F18 art. 17].
- **Formatos FF-ASEA-048 y FF-ASEA-044**, o el formato del Anexo I en expendio [F18][F19].
- **Firmas**: alta dirección (política), representante legal (solicitud y programa), representante técnico (plan de hallazgos) [F18 art. 30].
- **Resultado**: constancia de Registro + **CURR**, y **Autorización de la implementación** por proyecto [F18 art. 12, 21][F19 art. 12].

---

## 5. Trámite

| Dato | Industrial | Expendio / distribución |
|---|---|---|
| Autoridad | ASEA [F21] | ASEA |
| Homoclave | **ASEA-00-021** Registro; **ASEA-00-022** Autorización [F8][FUND §3] | **ASEA-01-005** expendio; **ASEA-01-006** y **01-007** distribución; **ASEA-01-008** modificación [F8][FUND §3] |
| Cuándo | Registro antes de construir; autorización antes de operar [F18 arts. 7, 15] | Antes de cualquier etapa [F19 art. 8] |
| Prevención (autoridad) | Registro: 10 días; autorización: ≤ 20 días hábiles [F18 arts. 9, 18] | ≤ 10 días hábiles [F19 art. 9] |
| Para subsanar | Registro: 10 días hábiles; autorización: 15 [F18 arts. 9, 18] | 10 días hábiles [F19 art. 9] |
| Observaciones | Una sola vez, ≤ 50 días hábiles; **30** para atender; suspende el plazo [F18 art. 20] | ≤ 40 días hábiles; 30 para atender [F19 art. 10] |
| Resolución | Registro: 15 días hábiles [F18 art. 11]; Autorización: 90 días hábiles → **124 días naturales** [F18 art. 19][F8] | 60 días hábiles → **82 días naturales** [F19 art. 11][F8] |
| Vigencia | Durante toda la vida del proyecto, con operación permanente [F18 art. 28]; ARSH cada 5 años | Ídem [F19 art. 35] |
| Obligaciones | Informe anual ASEA-00-027 (1er trimestre, FF-ASEA-061); auditoría externa bienal **sin presentar** el informe ni los semestrales (eliminados el 02-11-2026) [F18 arts. 29 BIS-31][FUND F10] | Ídem [F19 arts. 37-40][FUND F10] |
| Si niegan | Se puede presentar una nueva solicitud [F18 arts. 13, 22][F19 art. 13] | Ídem |

---

## 6. Causas de prevención, desechamiento o negativa

| Tipo | Causa | Fundamento |
|---|---|---|
| Prevención | Falta un requisito de los arts. 8 o 17 (formato, documento puente, dictamen, permiso, pago, poder, CURR, programa) | [F18 arts. 9, 18][F19 art. 9][F3 art. 17-A] |
| Desechamiento | No subsanar en el plazo | [F3 art. 17-A] |
| Negativa del registro | Documentación que no cumple el Anexo I; sistema **no acorde con la normativa y las mejores prácticas**; incumplimientos del sistema anterior (cambio de sistema) | [F18 art. 12] |
| Negativa de la autorización | No satisfacer los requisitos; en expendio, también **no atender las observaciones** | [F18 art. 21 fr. II][F19 art. 12] |
| Riesgo posterior | No presentar informes o auditorías → supervisión y sanción | [F18 arts. 29-32] (sanción exacta **POR CONFIRMAR** en la Ley ASEA) |

---

## 7. Mapeo O.M.E.G.A.

| Paso | Hoy (Pilar C) | Estado | Falta |
|---|---|---|---|
| S0 régimen | — | FALTA | Árbol industrial vs. expendio y flujo registro → autorización |
| S1 diagnóstico | — | FALTA | Checklist de los 18 elementos con evidencia |
| S2 ARSH | Pilar A | PARCIAL | Liga al elemento III; alerta de 5 años |
| S3 documentos | +50 manuales, procedimientos y formatos (docxtpl) | TIENE | Variables por instalación (procesos, equipos, organigrama, matriz legal), no solo nombre y logo |
| S4 documento puente | — | FALTA | Generación automática Anexo I → documento → sección |
| S5 dictamen | — | FALTA (externo) | Paquete listo para el Tercero Autorizado |
| S6–S8 solicitudes | — | FALTA | Llenado de FF-ASEA-048 y 044; Programa de Implementación ≤ 2 años |
| S10 observaciones | — | FALTA | Plantilla de respuesta punto por punto con contador de 30 días hábiles |
| S11–S12 post | — | FALTA | Calendario: informe anual ASEA-00-027 y auditoría bienal (con la evidencia guardada) |
| Gates | — | FALTA | Detector de placeholders y de datos de otro cliente |

---

## Tabla de fuentes

| F# | Documento | Emisor | Fecha | Artículo/uso | URL |
|---|---|---|---|---|---|
| F3 | LFPA | Congreso | últ. ref. DOF 14-11-2025 | art. 17-A | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPA.pdf |
| F8 | Acuerdo de tiempos de respuesta ASEA | ASEA | DOF 26-11-2020 | 00-022: 124 días naturales; 01-005, 01-007, 01-008: 82 días naturales | https://sidof.segob.gob.mx/notas/docFuente/5605872 |
| F14 | Reglas OPE 2.0 (fuente secundaria) | ASEA | DOF 03-07-2025 | ingreso electrónico | https://hlc.com/es/publications/asea-lanza-ope-20-nueva-era-para-tramites-electronicos-en-el-sector-hidrocarburos |
| F15 | Guía ARSH | ASEA | rev. 10-08-2020 | elemento III | https://www.gob.mx/cms/uploads/attachment/file/569599/V.Web_GUIA_ARSH_10.08.2020.pdf |
| F18 | DACG SASISOPA (industrial), texto vigente | ASEA | DOF 13-05-2016; últ. mod. 04-05-2020 | arts. 2, 6–22, 27–31; Anexos I, II, IV, V | https://www.gob.mx/cms/uploads/attachment/file/552807/DACG_s_SASISOPA_Insdutrial_Texto_Vigente.pdf |
| F19 | DACG SASISOPA expendio de GN, distribución y expendio de GLP y petrolíferos | ASEA | DOF 16-06-2017 (vigor 14-10-2017); últ. mod. DOF 02-08-2018 (texto de la modificación no revisado aquí) | arts. 8–16, 27, 35–40 | https://www.gob.mx/cms/uploads/attachment/file/231626/2017_06_16_MAT_semarnat2a_SASISOPA_Expendio.pdf |
| F20 | SASISOPA para expendio y distribución al público | ASEA | 10-08-2018 | marco, guía tipo | https://www.gob.mx/asea/acciones-y-programas/sasisopa-para-actividades-de-expendio-y-distribucion-al-publico |
| F21 | Ley de la ASEA | Congreso | DOF 11-08-2014; últ. ref. 11-05-2022 | art. 13 (18 elementos) | https://www.diputados.gob.mx/LeyesBiblio/ |
| FUND | omega-asea/01_fundamentos/fundamentos.md (§3; F10 = Acuerdo ASEA DOF 02-11-2026 que elimina ASEA-00-026, -028 y -029, verificado) | O.M.E.G.A. | 2026 | homoclaves 00-021, 00-025, 00-027, 01-006 | https://dof.gob.mx/nota_detalle.php?codigo=5802719&fecha=02/11/2026 |
| F22 | Ley del Sector Hidrocarburos | Congreso | DOF 18-03-2025 | abroga la Ley de Hidrocarburos; CNE | https://www.diputados.gob.mx/LeyesBiblio/ref/lsh.htm |

## POR CONFIRMAR
1. Monto 2026 del aprovechamiento (ver punto 3).
2. Texto de la modificación de 2018 a la DACG de expendio: ¿sigue exigiendo el dictamen del tercero y los mismos plazos?
3. Monto del aprovechamiento 2026 por registro y autorización.
4. Si la DACG industrial cambió después del 04-05-2020 (el texto vigente revisado es de esa fecha).
5. Cómo la ASEA trata los permisos CRE heredados ahora que existe la CNE (LSH 2025).
6. Sanciones por no presentar informes o auditorías (Ley ASEA).
