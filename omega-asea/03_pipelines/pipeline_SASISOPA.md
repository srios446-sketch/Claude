# Pipeline SASISOPA · Sistema de Administración de Seguridad Industrial, Seguridad Operativa y Protección al Medio Ambiente (ASEA)

> Subagente C · Pipeline · corte 9-dic-2026 · independiente de herramienta
> Regla: toda afirmación normativa lleva [F#]. Sin fuente = **POR CONFIRMAR**.
> Limitación: PDFs oficiales no abiertos directamente (red bloqueada); citas desde resultados de búsqueda que apuntan a las URLs. **Confirmar artículos antes de producción.**

## TL;DR

- **Hay dos regímenes de DACG** → (a) **"industrial"** (exploración, extracción, transporte, almacenamiento, etc.; DACG 2016 con reformas) y (b) **expendio al público / distribución** (estaciones de servicio, gas LP, gas natural; DACG DOF 16-jun-2017, modificadas 2-ago-2018) [F20][F22]. **Primero decidir cuál aplica.**
- **Plazos (régimen industrial, texto vigente)**: admisión 20 días hábiles; observaciones dentro de 50 días hábiles; 30 días hábiles para atenderlas; **resolución 90 días hábiles** [F20]; prevención en 10 días hábiles [F21]. Otra fuente cita 60 días hábiles (comercial) → **POR CONFIRMAR por régimen** [F10][F35].
- **Formato de solicitud**: FF-ASEA-044 (registro/autorización) [F21]; modificaciones de la autorización: **ASEA-01-008** [F23].
- **18 elementos** del sistema (lista abajo) → el paquete "+50 manuales/procedimientos/formatos" de O.M.E.G.A. debe **demostrar cada elemento con evidencia, no solo con plantillas** [F20] (artículo exacto **POR CONFIRMAR**).
- **Causa nº1 de rechazo esperable**: documentos genéricos con nombre/logo cambiado pero **sin adecuación a la instalación real** (ARSH, requisitos legales, organigrama, procesos) → POR CONFIRMAR como criterio publicado; consistente con la exigencia de "documento puente" y anexos de conformación [F36].

---

## 1. Entradas

### 1.1 Administrativas
| Campo | Tipo | Quién | Fundamento |
|---|---|---|---|
| Razón social, RFC, domicilio, correo para notificaciones | texto | Cliente | [F3 art. 15] |
| Acta constitutiva, poder del representante, identificación | PDF | Cliente | [F3 art. 15, 19] |
| Permiso de la actividad (CNE / antes CRE) y número | texto + PDF | Cliente | **POR CONFIRMAR** tras LSH 2025 [F26] |
| Lista de instalaciones (una o varias estaciones del mismo titular) con dirección y coordenadas | tabla | Cliente | Expendio: un registro para varias estaciones de la misma actividad (art. 15 DACG expendio) [F22] |
| **Representante técnico** (nombre, cargo, acreditación de conocimientos) | texto + PDF | Cliente | [F36] (formato **POR CONFIRMAR**) |
| Manifiesto bajo protesta de decir verdad | firmado | Representante legal | Formulario OPE [F37] |
| Pago de derechos (si aplica) | comprobante | Cliente | **POR CONFIRMAR** artículo LFD [F25] |

### 1.2 Técnicas (para personalizar cada elemento)
| Dato | Tipo | Quién | Uso |
|---|---|---|---|
| Organigrama, puestos, responsables, número de trabajadores por turno | tabla | Cliente | Elementos V, VI, VII |
| Descripción de procesos, equipos críticos, tanques, dispensarios, capacidades | tabla | Cliente | Elementos II, X, XI |
| **ARSH vigente** (o insumos para elaborarlo) | documento | Sebastian (pipeline ARSH) | Elemento II |
| Aspectos ambientales (residuos, emisiones, descargas, ruido) | tabla | Cliente | Elemento II |
| Inventario de requisitos legales aplicables (NOM-ASEA, NOM-STPS, LGEEPA, locales) | matriz | Sebastian | Elemento III |
| Contratistas y servicios críticos | tabla | Cliente | Elemento XII |
| Programa de mantenimiento, bitácoras, certificados de calibración/pruebas | PDF/tabla | Cliente | Elemento XI |
| Plan/Protocolo de respuesta a emergencias, brigadas, simulacros | PDF | Cliente | Elemento XIII [F32] |
| Historial de incidentes | tabla | Cliente | Elemento XVI |
| Logo, nombre comercial, datos de encabezado | imagen + texto | Cliente | Plantillas docxtpl |

---

## 2. Pasos en orden

| # | Paso | Detalle |
|---|---|---|
| S0 | **Determinar régimen y trámite** | Industrial vs. expendio/distribución [F20][F22]; ¿registro de conformación, autorización, o modificación (ASEA-01-008)? [F23][F37] |
| S1 | **Diagnóstico de brechas** | Visita/entrevista; checklist por elemento; evidencia existente. |
| S2 | **Elaborar/actualizar ARSH** | Pipeline ARSH → insumo del elemento II [F16]. |
| S3 | **Conformar los 18 elementos** (políticas, manuales, procedimientos, formatos, registros) — ver tabla abajo [F20]. | |
| S4 | **Documento puente / matriz de correspondencia** | Tabla requisito DACG → documento → sección/página donde se cumple [F36] (nombre y formato oficial **POR CONFIRMAR**). |
| S5 | **Programa de implementación** | Cronograma por elemento, responsables, recursos (**POR CONFIRMAR** si es anexo obligatorio por régimen). |
| S6 | **Revisión y firma** | Política firmada por la alta dirección; manuales aprobados; control de versiones. |
| S7 | **Integración y solicitud** | FF-ASEA-044 [F21] (o formato vigente tras acuerdo 5-nov-2025 [F11] → **POR CONFIRMAR**), anexos de conformación con elementos de la Ley art. 13 [F24][F36]. |
| S8 | **Ingreso** | Ventanilla ASEA u OPE 2.0 (el formulario OPE incluye opciones de registro de conformación y de autorización) [F13][F37]. |
| S9 | **Atender prevención/observaciones** | Prevención 10 días hábiles [F21]; observaciones ≤ 50 días hábiles tras admisión, 30 días hábiles para atender [F20]. |
| S10 | **Implementación y operación** | Registros vivos (capacitaciones, simulacros, mantenimiento, auditorías). |
| S11 | **Obligaciones posteriores** | Informes de desempeño, auditorías (internas/externas por Tercero Autorizado), actualizaciones por cambios → **periodicidades POR CONFIRMAR** [F20][F22][F38]. |

### Los 18 elementos (S3) [F20] — numeración y artículo **POR CONFIRMAR** contra texto DOF
| # | Elemento | Evidencia mínima que debe existir |
|---|---|---|
| I | Política | Política firmada, difundida |
| II | Identificación de peligros y aspectos ambientales, análisis de riesgo y evaluación de impactos | ARSH + matriz de aspectos ambientales |
| III | Requisitos legales | Matriz de requisitos con evaluación de cumplimiento |
| IV | Objetivos, metas e indicadores | Tabla con línea base y meta |
| V | Funciones, responsabilidades y autoridad | Organigrama, descripciones de puesto, designación de representante técnico |
| VI | Competencia del personal, capacitación y entrenamiento | DNC, programa, constancias |
| VII | Comunicación, participación y consulta | Procedimiento + registros |
| VIII | Control de documentos y registros | Procedimiento, lista maestra |
| IX | Mejores prácticas y estándares | Lista de estándares adoptados |
| X | Control de actividades y procesos (incl. administración del cambio, permisos de trabajo) | Procedimientos operativos |
| XI | Integridad mecánica y aseguramiento de la calidad | Programa de mantenimiento, inspecciones |
| XII | Seguridad de contratistas | Criterios de selección y supervisión |
| XIII | Preparación y respuesta a emergencias | Protocolo/plan, simulacros [F32] |
| XIV | Monitoreo, verificación y evaluación | Indicadores, inspecciones |
| XV | Auditorías | Programa y procedimiento de auditoría |
| XVI | Investigación de incidentes y accidentes | Procedimiento, análisis causa raíz |
| XVII | Revisión de resultados (por la dirección) | Minuta de revisión |
| XVIII | Informes de desempeño | Formato e informe periódico |

---

## 3. Validaciones por paso (gates)

| Gate | Revisión | Bloquea si… |
|---|---|---|
| G-S0 | Régimen correcto, trámite correcto (registro vs autorización vs modificación) | Se usa formato del otro régimen |
| G-S2 | ARSH específico de la instalación y vigente | ARSH genérico o de otra instalación |
| G-S3 | **Cada elemento** con documento + evidencia; ningún campo de plantilla sin llenar (`{{ }}` residuales, "XXXX", logo faltante); nombres, razón social y dirección idénticos en todo el paquete | Un solo placeholder o dato ajeno (otro cliente) |
| G-S4 | Documento puente cubre 100 % de requisitos con referencia exacta | Requisito sin referencia |
| G-S6 | Firmas de alta dirección y representante técnico; fechas coherentes; versión controlada | Política sin firma |
| G-S7 | Formato vigente, protesta, poder, permiso | Faltante → prevención [F3 art. 17-A][F21] |
| G-S9 | Cada observación de ASEA respondida punto por punto con referencia a página | Respuesta genérica |

---

## 4. Salidas

- **Paquete documental** por elemento (manual del sistema, ~procedimientos, formatos, registros) con nombre/logo del cliente.
- **Documento puente / matriz de conformación** (Anexo de requisitos de conformación) [F36].
- **ARSH** de la instalación [F16].
- **Solicitud** FF-ASEA-044 o vigente [F21]; manifiesto bajo protesta [F37].
- **Programa de implementación** (**POR CONFIRMAR** obligatoriedad).
- Firmas: representante legal, alta dirección (política), representante técnico.
- **Ingreso**: ventanilla ASEA u **OPE 2.0** [F13][F37].
- Resultado: oficio de registro de conformación y/o **autorización** del SASISOPA [F22][F37].

---

## 5. Trámite

| Dato | Valor | Fuente |
|---|---|---|
| Autoridad | ASEA | [F24] |
| Homoclaves | Autorización/registro: **POR CONFIRMAR** (búsqueda no confirmó); modificación: **ASEA-01-008** | [F23] |
| Formato | FF-ASEA-044 | [F21] |
| Admisión | 20 días hábiles | [F20] |
| Prevención | 10 días hábiles | [F21] |
| Plazo para subsanar prevención | Mínimo 5 días hábiles (LFPA) salvo plazo DACG | [F3 art. 17-A] |
| Observaciones | ≤ 50 días hábiles desde admisión; regulado tiene 30 días hábiles | [F20] |
| Resolución | **90 días hábiles** (industrial, texto vigente); 60 días hábiles citado para comercial y en acuerdo 2020 → **POR CONFIRMAR** por régimen | [F20][F10][F35] |
| Vigencia | **POR CONFIRMAR** (la autorización se mantiene mientras se cumpla; actualizaciones por cambios) | — |
| Obligaciones | Informe de desempeño (elemento XVIII), auditorías con Tercero Autorizado, modificaciones por cambios (ASEA-01-008), seguros (ASEA-00-034 a 037) | [F20][F23][F34][F38] (periodicidad **POR CONFIRMAR**) |

---

## 6. Causas de prevención, desechamiento o negativa

- **Prevención**: falta de poder, permiso, protesta, formato o anexo de conformación [F3 art. 17-A][F21].
- **Desechamiento**: no desahogar prevención en plazo [F3 art. 17-A].
- **Observaciones / negativa**:
  - Elemento faltante o sin evidencia de adecuación a la instalación [F20].
  - ARSH ausente, genérico o desactualizado [F16][F20].
  - Matriz de requisitos legales incompleta o con normas abrogadas [F20].
  - No atender observaciones en 30 días hábiles → consecuencia exacta **POR CONFIRMAR** (negativa o tener por no presentada) [F20].
  - Representante técnico sin acreditar conocimientos [F36].
  - Inconsistencias (razón social, permisos, instalaciones) entre solicitud y paquete.
- Criterios internos de evaluación: Manual de procedimientos de evaluación SASISOPA comercial (copia no oficial) [F35] → **POR CONFIRMAR** versión oficial.

---

## 7. Mapeo O.M.E.G.A.

| Paso | Hoy (Pilar C) | Estado | Falta |
|---|---|---|---|
| S0 régimen/trámite | — | FALTA | Árbol de decisión industrial vs expendio |
| S1 diagnóstico | — | FALTA | Checklist por elemento con evidencia |
| S2 ARSH | Pilar A | PARCIAL | Conectar salida ARSH al elemento II |
| S3 18 elementos | +50 manuales/procedimientos/formatos docxtpl | TIENE | Variables por instalación (no solo nombre/logo): procesos, equipos, organigrama, requisitos legales |
| S4 documento puente | — | FALTA | Generación automática requisito→documento→página |
| S5 programa | — | FALTA | Cronograma de implementación |
| S6 firmas/versiones | — | FALTA | Control de firmas y versiones |
| S7–S8 solicitud/ingreso | — | FALTA | Llenado FF-ASEA-044 y checklist OPE |
| S9 observaciones | — | FALTA | Plantilla de respuesta punto por punto |
| S10–S11 post | — | FALTA | Calendario de informes, auditorías, actualizaciones |
| Gates | — | FALTA | Detector de placeholders y datos de otro cliente |

---

## Tabla de fuentes

| F# | Documento | Emisor | Fecha | Artículo/uso | URL |
|---|---|---|---|---|---|
| F3 | LFPA | Congreso | últ. ref. consultada 18-05-2018 | arts. 15, 17-A, 19 | https://mley.mx/LFPA/articulo/17-A/ |
| F10 | Acuerdo que simplifica tiempos de respuesta de trámites ASEA | ASEA | DOF 26-11-2020 | plazos por homoclave | https://www.dof.gob.mx/nota_detalle.php?codigo=5605872&fecha=26/11/2020 |
| F11 | Acuerdo de acciones de simplificación ASEA | ASEA | DOF 05-11-2025 | formatos | https://sidof.segob.gob.mx/notas/docFuente/5771951 |
| F13 | Reglas OPE 2.0 | ASEA | DOF 03-07-2025 | ingreso | https://www.gtlaw.com/ar/insights/2025/7/publicacion-reglas-generales-asea |
| F16 | Guía ARSH | ASEA | rev. 10-08-2020 | elemento II | https://www.gob.mx/cms/uploads/attachment/file/569599/V.Web_GUIA_ARSH_10.08.2020.pdf |
| F20 | DACG lineamientos SASISOPA (texto vigente, régimen industrial) | ASEA | DOF orig. 2016 (**POR CONFIRMAR**) | plazos 20/50/30/90; elementos | https://www.gob.mx/cms/uploads/attachment/file/552807/DACG_s_SASISOPA_Insdutrial_Texto_Vigente.pdf |
| F21 | Acuerdo que modifica DACG SASISOPA | ASEA | **POR CONFIRMAR** | prevención 10 días; FF-ASEA-044 | https://sidof.segob.gob.mx/notas/docFuente/5592736 |
| F22 | SASISOPA para expendio y distribución al público | ASEA | DACG DOF 16-06-2017; mod. 02-08-2018 | régimen expendio; art. 15 | https://www.gob.mx/asea/acciones-y-programas/sasisopa-para-actividades-de-expendio-y-distribucion-al-publico |
| F23 | Ficha ASEA-01-008 (modificación de autorización) | CONAMER | 2026 | modificación | https://catalogonacional.gob.mx/FichaTramite?traHomoclave=ASEA-01-008 |
| F24 | Ley de la ASEA | Congreso | DOF 11-08-2014 | art. 13 (elementos del sistema; **POR CONFIRMAR**) | https://www.diputados.gob.mx/LeyesBiblio/ (archivo **POR CONFIRMAR**) |
| F25 | Ley Federal de Derechos | Congreso | 2026 | derechos ASEA **POR CONFIRMAR** | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFD.pdf |
| F26 | Ley del Sector Hidrocarburos | Congreso | DOF 18-03-2025 | permisos | https://www.diputados.gob.mx/LeyesBiblio/ref/lsh.htm |
| F32 | DACG Protocolo de Respuesta a Emergencias | ASEA | **POR CONFIRMAR** | elemento XIII | https://www.gob.mx/cms/uploads/attachment/file/868482/DACG_PRE_-_TEXTO_VIGENTE.pdf |
| F34 | Trámites de seguros ASEA | ASEA | **POR CONFIRMAR** | seguros | https://www.gob.mx/cms/uploads/attachment/file/389932/ASEA-00-034.pdf |
| F35 | Manual de procedimientos evaluación SASISOPA comercial (copia no oficial) | ASEA (vía Scribd) | **POR CONFIRMAR** | 60 días hábiles | https://www.scribd.com/document/587883689/MP-EVALUACION-DE-SASISOPA-COMERCIAL |
| F36 | Convocatoria Terceros SASISOPA comercial (anexo de conformación y documento puente) | ASEA | DOF 04-01-2018 | documento puente; representante | https://dof.gob.mx/nota_detalle.php?codigo=5510047&fecha=04%2F01%2F2018 |
| F37 | Formulario de trámite OPE (registro de conformación / autorización expendio; protesta) | ASEA | consulta 2026 | opciones del trámite | https://piu.ope.asea.gob.mx/ |
| F38 | Convocatoria Terceros Autorizados (lineamientos) | ASEA | **POR CONFIRMAR** | auditorías externas | https://sidofqa.segob.gob.mx/notas/docFuente/5617028 |

## POR CONFIRMAR
1. Homoclaves vigentes de registro de conformación y autorización (industrial y expendio).
2. Plazo de resolución por régimen (90 vs 60 días hábiles) y efecto del acuerdo de 2020 y de 5-nov-2025.
3. Numeración exacta y artículo de los 18 elementos (DACG y Ley ASEA art. 13).
4. Periodicidad del informe de desempeño y de auditorías externas.
5. Pago de derechos para SASISOPA (¿existe cuota LFD?).
6. Formato oficial del documento puente y del programa de implementación.
7. Consecuencia de no atender observaciones en 30 días hábiles.
8. Autoridad emisora del permiso (CNE) tras LSH 2025.
