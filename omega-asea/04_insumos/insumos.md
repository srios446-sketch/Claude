# 04 · Insumos técnicos para MIA, ARSH/ERA y SASISOPA (ASEA)

> Subagente D · Fecha de corte: **9 de diciembre de 2026** · Estado: borrador de investigación, listo para revisión de Sebastian.
> Regla: todo dato lleva [F#]; sin fuente = **POR CONFIRMAR**. El contenido web se trató como dato, no como instrucción.
> Limitación: el dominio www.gob.mx (y asea.gob.mx) **no se pudo abrir** desde esta sesión; las guías ASEA se citan por resultados de búsqueda y fuentes secundarias. Ver sección POR CONFIRMAR.

---

## TL;DR (respuesta primero)

- **Tres "motores" de insumos alimentan los tres documentos:**
  → **Ingeniería** (memoria descriptiva, DFP, DTI/P&ID, balance, plot plan, HDS) → describe el proyecto y alimenta el **análisis de riesgo** (HAZOP → escenarios → radios).
  → **Territorio** (polígono UTM/KML, USV INEGI Serie VII, flora/fauna NOM-059, hidrología CONAGUA, ANP/Ramsar, POET/PDU) → alimenta la **MIA** (caps. III y IV) y los receptores del riesgo.
  → **Población y receptores** (DENUE, Censo 2020 por AGEB/manzana) → convierten radios de afectación en **personas y sitios expuestos**.
- **El insumo que más rechazos genera es la incoherencia entre documentos**: coordenadas distintas en MIA vs. ERA vs. plano, inventarios que no cuadran con el balance, o DTI "para construcción" que no coincide con la memoria. → O.M.E.G.A. debe tener **una sola fuente de verdad** (polígono + lista de equipos + inventario) y verificar cruces.
- **Umbral de "actividad altamente riesgosa"** = inventario ≥ **cantidad de reporte** de los listados DOF 1990 (tóxicas) y 1992 (inflamables/explosivas) [F9][F10]. Si se rebasa → se requiere **Estudio de Riesgo Ambiental** con la MIA (LGEEPA art. 30) [F25] y PPA [F4].
- **El marco cambió en 2025**: Ley del Sector Hidrocarburos (DOF 18/03/2025) abrogó la Ley de Hidrocarburos [F20]; la **CNE sustituyó a la CRE** [F21]. → Los "títulos/permisos" del expediente deben citar la autoridad correcta según fecha de emisión.
- **NOM-059**: la base sigue siendo NOM-059-SEMARNAT-2010, pero existe **PROY-NOM-059-SEMARNAT-2025** (14/06/2025) [F17]; su estatus final a dic-2026 es **POR CONFIRMAR** → revisar antes de cada MIA.
- **Formatos de entrada para O.M.E.G.A. hoy**: PDF/imagen (planos, DTI), DOCX/PDF (memorias), XLSX (balances, inventarios), KML/SHP (polígono). DWG → a futuro.

**Siguiente paso de 2 minutos:** abrir la sección "POR CONFIRMAR" y marcar cuáles guías ASEA ya tienes en PDF local (ARSH 2020, MIA-P ASEA, DACG SASISOPA vigente).

---

## 1. Matriz insumo × documento

Leyenda: **O** = obligatorio · **Op** = opcional / según caso · **NA** = no aplica. "Según caso" se explica en la ficha.

| # | Insumo | MIA-P | ARSH / ERA | SASISOPA |
|---|---|---|---|---|
| I-1 | Memoria descriptiva del proyecto | **O** | **O** | **O** |
| I-2 | DFP (diagrama de flujo de proceso) | **O** | **O** | Op |
| I-3 | DTI / P&ID | Op | **O** | **O** |
| I-4 | Balance de materia y energía | Op | **O** | Op |
| I-5 | Plano de localización general (plot plan) | **O** | **O** | **O** |
| I-6 | Plano de clasificación de áreas peligrosas | NA | **O** | **O** |
| I-7 | Isométricos de tubería | NA | Op | Op |
| I-8 | Hojas de datos de equipo | Op | **O** | **O** |
| I-9 | HDS de sustancias (NOM-018-STPS) | Op | **O** | **O** |
| I-10 | Filosofía de operación y control | Op | **O** | **O** |
| I-11 | Sistemas de seguridad (SCI, paro de emergencia, F&G) | Op | **O** | **O** |
| I-12 | Memorias de cálculo (tuberías, recipientes) | NA | Op | **O** |
| I-13 | Estudios de integridad mecánica | NA | Op | **O** |
| A-1 | Estudio topográfico | **O** | Op | NA |
| A-2 | Coordenadas UTM del polígono y trazo (SHP/KML) | **O** | **O** | Op |
| A-3 | Uso de suelo y vegetación (INEGI Serie VII) | **O** | Op | NA |
| A-4 | Estudios de flora y fauna (NOM-059) | **O** | NA | NA |
| A-5 | Hidrología (cuencas, acuíferos CONAGUA) | **O** | Op | NA |
| A-6 | Edafología | **O** | NA | NA |
| A-7 | Geología / geomorfología / sismicidad | **O** | Op | NA |
| A-8 | Clima (normales climatológicas) | **O** | **O** | NA |
| A-9 | ANP y sitios Ramsar | **O** | NA | NA |
| A-10 | Ordenamientos ecológicos (POEGT/POER/POEL) | **O** | NA | NA |
| A-11 | Planes/programas de desarrollo urbano | **O** | Op | NA |
| A-12 | Compatibilidad de uso de suelo municipal | **O** | Op | Op |
| R-1 | Inventario de sustancias vs. cantidades de reporte | Op | **O** | **O** |
| R-2 | Datos meteorológicos para ALOHA/PHAST | NA | **O** | NA |
| R-3 | Censo de receptores vulnerables (DENUE) | Op | **O** | Op |
| R-4 | Población (Censo 2020 AGEB/manzana) | Op | **O** | NA |
| R-5 | Estudio HAZOP / What-If / LOPA (producto intermedio) | NA | **O** | **O** |
| D-1 | Acta constitutiva | **O** | **O** | **O** |
| D-2 | Poder notarial del representante legal | **O** | **O** | **O** |
| D-3 | RFC / constancia de situación fiscal | **O** | **O** | **O** |
| D-4 | Título/permiso (CNE ex-CRE, SENER) | Op | Op | **O** |
| D-5 | Pago de derechos (LFD) | **O** | Op | Op |
| D-6 | Responsivas técnicas | **O** | **O** | **O** |
| D-7 | Cédulas profesionales | **O** | **O** | **O** |

Notas de la matriz:
- → "O" para MIA se basa en el contenido del Reglamento LGEEPA-MEIA art. 12 (8 fracciones) [F1] y guías SEMARNAT [F3]. La guía específica ASEA de MIA-P sector hidrocarburos es **POR CONFIRMAR** (no se pudo abrir).
- → "O" para ARSH se basa en la definición del ARSH (identificación de peligros + evaluación + análisis de riesgos de proceso) [F7] y en la Guía ARSH ASEA ago-2020 [F6] (contenido detallado **POR CONFIRMAR**).
- → "O" para SASISOPA se basa en los elementos de la DACG SASISOPA (DOF 13/05/2016) [F8]; numeración y anexos vigentes **POR CONFIRMAR**.
- → ERA (riesgo ambiental, ligado a MIA) y ARSH (riesgo de proceso, ligado a SASISOPA) usan casi los mismos insumos de ingeniería; **la diferencia es el destino** (autorización ambiental vs. sistema de gestión).

---

## 2. Fichas por insumo

Formato de cada ficha: **Qué es** · **Formato** · **Elabora / firma** · **Sirve para** · **Se transforma en** · **Fuente gratuita** · **Errores que causan prevención/rechazo**.

### A. Ingeniería

#### I-1 · Memoria descriptiva
- **Qué es:** narrativa técnica del proyecto completo.
- **Formato:** DOCX/PDF, 20–200 pp.
- **Elabora / firma:** ingeniería del promovente o EPC; firma ingeniero responsable con cédula.
- **Sirve para:** MIA cap. II "Descripción del proyecto" (Reg. MEIA art. 12-II) [F1]; ARSH/ERA "descripción del proceso" [F6]; SASISOPA "alcance/instalación" [F8].
- **Se transforma en:** → lista maestra de equipos, etapas (preparación, construcción, operación, abandono), calendario, insumos y residuos → matriz de impactos y lista de nodos.
- **Fuente gratuita:** no aplica (la genera el cliente).
- **Errores típicos:** capacidad o superficie distintas a la de planos; omitir etapa de **abandono**; describir equipos que no aparecen en DTI; no indicar volúmenes de residuos, agua y emisiones.

#### I-2 · DFP (PFD)
- **Qué es:** flujo principal con corrientes numeradas.
- **Formato:** PDF/DWG; tabla de corrientes adjunta.
- **Elabora / firma:** ingeniería de proceso.
- **Sirve para:** MIA descripción del proceso; ARSH identificación de secciones de proceso.
- **Se transforma en:** → corrientes con P, T, flujo y composición → **condiciones de fuga** de cada escenario.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** tabla de corrientes ausente o incongruente con balance; revisión desactualizada.

#### I-3 · DTI / P&ID
- **Qué es:** tuberías, instrumentos, válvulas y lazos de control.
- **Formato:** PDF/imagen hoy; DWG a futuro. Simbología ISA 5.1 (**POR CONFIRMAR** si ASEA la exige expresamente).
- **Elabora / firma:** ingeniería de proceso/instrumentación; revisión "aprobado para construcción" o "as built".
- **Sirve para:** ARSH (base de HAZOP; HAZOP es método reconocido en la guía ASEA 2020 [F6]); SASISOPA (control de cambios, integridad mecánica, procedimientos) [F8].
- **Se transforma en:** → **nodos HAZOP** (tramos con intención de diseño) → desviaciones (más/menos flujo, presión, temperatura) → causas, consecuencias, salvaguardas → **escenarios de riesgo** → jerarquización (matriz frecuencia × consecuencia) → modelado.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** DTI ilegibles (escaneo de baja resolución); sin cuadro de revisiones; válvulas de alivio (PSV) sin set point; DTI no coincide con la instalación real (**as built** faltante en instalaciones existentes).

#### I-4 · Balance de materia y energía
- **Qué es:** cuantifica entradas, salidas y pérdidas.
- **Formato:** XLSX/PDF; salida de simulador (HYSYS, etc.).
- **Elabora / firma:** ingeniería de proceso.
- **Sirve para:** ARSH/ERA (inventarios por sección, condiciones de liberación); MIA (emisiones, consumo de agua y energía).
- **Se transforma en:** → masa liberable por escenario → término fuente para ALOHA/PHAST; → estimación de emisiones a la atmósfera en MIA.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** unidades mezcladas; no cuadra con capacidad declarada en la memoria o en el título/permiso.

#### I-5 · Plano de localización general (plot plan)
- **Qué es:** distribución de equipos dentro del predio.
- **Formato:** PDF/DWG con cuadro de construcción y coordenadas.
- **Elabora / firma:** ingeniería civil/mecánica; firma con cédula.
- **Sirve para:** MIA (ubicación de obras, superficies); ARSH/ERA (base del **mapa de afectación**); SASISOPA (rutas de evacuación, puntos de reunión).
- **Se transforma en:** → capa georreferenciada → superposición de radios → distancias a colindancias y receptores.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** sin georreferencia o con datum distinto al polígono (**ITRF2008/WGS84 vs. NAD27**); escala no indicada; superficies que no suman lo declarado.

#### I-6 · Plano de clasificación de áreas peligrosas
- **Qué es:** zonas con atmósferas inflamables posibles.
- **Formato:** PDF/DWG en planta y elevación.
- **Elabora / firma:** ingeniería eléctrica; criterio NOM-001-SEDE-2012 art. 500/505 (Clase I, Div. 1/2 o Zonas 0/1/2) [F18]; en sector PEMEX históricamente NRF-036-PEMEX [F24].
- **Sirve para:** ARSH (fuentes de ignición y salvaguardas); SASISOPA (permisos de trabajo, control de ignición).
- **Se transforma en:** → lista de fuentes de ignición controladas → probabilidad de ignición en escenarios → requisitos de permisos de trabajo en caliente.
- **Fuente gratuita:** texto de NOM-001-SEDE-2012 en DOF [F18].
- **Errores típicos:** clasificación inconsistente con DTI (equipos nuevos sin clasificar); usar norma extranjera sin vincularla a NOM.

#### I-7 · Isométricos
- **Qué es:** trazo 3D de cada línea.
- **Formato:** PDF/DWG con lista de materiales.
- **Elabora / firma:** ingeniería de tuberías.
- **Sirve para:** ARSH (longitudes e inventario atrapado entre válvulas); SASISOPA (integridad mecánica, puntos de medición de espesores).
- **Se transforma en:** → volumen entre válvulas de bloqueo → masa liberable del escenario.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** no se entregan o no corresponden al número de línea del DTI.

#### I-8 · Hojas de datos de equipo
- **Qué es:** especificación de cada equipo.
- **Formato:** XLSX/PDF por TAG.
- **Elabora / firma:** ingeniería de cada disciplina / fabricante.
- **Sirve para:** ARSH (presión/temperatura de diseño, capacidad); SASISOPA (integridad mecánica, mantenimiento).
- **Se transforma en:** → condiciones de diseño vs. operación → salvaguardas; → plan de mantenimiento.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** TAG distinto al del DTI; capacidades que no coinciden con inventario declarado.

#### I-9 · Hojas de datos de seguridad (HDS)
- **Qué es:** peligros y propiedades de sustancias.
- **Formato:** PDF, 16 secciones (SGA/NOM-018-STPS-2015 — **POR CONFIRMAR** cita exacta).
- **Elabora / firma:** proveedor de la sustancia.
- **Sirve para:** ARSH/ERA (propiedades para modelado, límites tóxicos, inflamabilidad); SASISOPA (comunicación de peligros, respuesta a emergencias); MIA (sustancias utilizadas).
- **Se transforma en:** → número CAS → cruce con **listados de actividades altamente riesgosas** [F9][F10] → límites (LII/LSI, IDLH, AEGL/ERPG) para ALOHA.
- **Fuente gratuita:** proveedores; bases públicas (p. ej. NOAA CAMEO Chemicals — **POR CONFIRMAR** para uso oficial).
- **Errores típicos:** HDS genéricas o en inglés; versión vencida; mezcla (gas LP, gasolina) sin composición.

#### I-10 · Filosofía de operación y control
- **Qué es:** cómo arranca, opera y para.
- **Formato:** DOCX/PDF.
- **Elabora / firma:** ingeniería de proceso/operación.
- **Sirve para:** ARSH (salvaguardas, modos de operación para HAZOP); SASISOPA (procedimientos operativos, arranque/paro seguro).
- **Se transforma en:** → intenciones de diseño por nodo → procedimientos críticos.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** no describe operación anormal ni de emergencia.

#### I-11 · Sistemas de seguridad (SCI, paro de emergencia, gas y fuego)
- **Qué es:** capas de protección del proceso.
- **Formato:** memorias + planos SCI + matriz causa-efecto.
- **Elabora / firma:** ingeniería de seguridad/contra incendio.
- **Sirve para:** ARSH (salvaguardas/LOPA); ERA (medidas de prevención); SASISOPA (preparación y respuesta a emergencias) [F8]; MIA (medidas preventivas cap. VI) [F1].
- **Se transforma en:** → reducción de frecuencia/consecuencia → riesgo residual → recomendaciones.
- **Fuente gratuita:** no aplica.
- **Errores típicos:** capacidad de agua contra incendio no justificada; matriz causa-efecto ausente.

#### I-12 · Memorias de cálculo (tuberías, recipientes)
- **Qué es:** justifica espesores y presiones.
- **Formato:** PDF/XLSX (ASME B31.3/B31.4/B31.8, ASME VIII — **POR CONFIRMAR** exigencia ASEA específica por instalación).
- **Elabora / firma:** ingeniero mecánico con cédula.
- **Sirve para:** SASISOPA (integridad mecánica, diseño); ARSH (presión máxima de operación).
- **Se transforma en:** → MAOP/MAWP → límites para desviaciones HAZOP.
- **Errores típicos:** sin firma o sin cédula; código de diseño no indicado.

#### I-13 · Estudios de integridad mecánica
- **Qué es:** estado real de equipos y ductos.
- **Formato:** informes de inspección (espesores, ILI, RBI).
- **Elabora / firma:** inspector/tercero; en algunos casos **Tercero Autorizado ASEA** (**POR CONFIRMAR** por tipo de instalación).
- **Sirve para:** SASISOPA (elemento integridad mecánica) [F8]; ARSH de instalaciones existentes (frecuencias de falla).
- **Errores típicos:** estudios vencidos; no ligan hallazgos con programa de mantenimiento.

### B. Ambientales y territoriales

#### A-1 · Estudio topográfico
- **Qué es:** relieve y linderos medidos en campo.
- **Formato:** DWG/PDF + archivo de puntos.
- **Elabora / firma:** topógrafo con cédula.
- **Sirve para:** MIA (superficies, cortes/rellenos, drenaje).
- **Errores típicos:** polígono topográfico ≠ polígono de escrituras ≠ polígono en MIA.

#### A-2 · Coordenadas UTM del polígono y trazo (SHP/KML)
- **Qué es:** geometría oficial del proyecto.
- **Formato:** SHP/KML + tabla de vértices (zona UTM, datum).
- **Elabora / firma:** topógrafo / SIG del consultor.
- **Sirve para:** MIA cap. II y III (ubicación y vinculación) [F1]; ERA/ARSH (mapa de afectación).
- **Se transforma en:** → **llave de todos los cruces SIG**: USV, ANP, Ramsar, POET, cuencas, acuíferos, AGEB, DENUE → delimitación del Sistema Ambiental Regional (SAR) y del área de influencia.
- **Fuente gratuita:** SIGEIA de SEMARNAT para validar contra capas oficiales [F23].
- **Errores típicos:** zona UTM equivocada; vértices que no cierran; datum no declarado; **trazo de ducto sin derecho de vía**; coordenadas distintas entre MIA, ERA y planos.

#### A-3 · Uso de suelo y vegetación (INEGI Serie VII)
- **Qué es:** cobertura vegetal y usos, 1:250 000.
- **Formato:** SHP vectorial; Serie VII (producción 2017–2021, 149 conjuntos) [F13].
- **Elabora / firma:** INEGI (dato oficial); el consultor lo cruza y verifica en campo.
- **Sirve para:** MIA cap. IV (sistema ambiental) y cap. V (impactos sobre vegetación); define si hay **cambio de uso de suelo en terrenos forestales** (trámite aparte — **POR CONFIRMAR** su integración en DTU).
- **Se transforma en:** → superficie afectada por tipo de vegetación → magnitud de impacto → medidas de compensación.
- **Fuente gratuita:** INEGI temas/usosuelo [F13]; IDEFOR-CONAFOR (copia nacional) [F13].
- **Errores típicos:** usar series viejas sin justificar; no verificar en campo (escala 1:250 000 no resuelve predios pequeños).

#### A-4 · Estudios de flora y fauna (NOM-059)
- **Qué es:** inventario biológico del sitio.
- **Formato:** informe + listados + coordenadas de muestreo + fotos.
- **Elabora / firma:** biólogo con cédula.
- **Sirve para:** MIA cap. IV (biótico) y VI (medidas: rescate y reubicación).
- **Se transforma en:** → especies en riesgo (NOM-059) → programa de rescate → condicionantes.
- **Fuente gratuita:** NOM-059-SEMARNAT-2010 (DOF); PROY-NOM-059-SEMARNAT-2025 publicado 14/06/2025 [F17]; Naturalista/GBIF/CONABIO como apoyo (**POR CONFIRMAR** aceptación como evidencia).
- **Errores típicos:** muestreo en una sola temporada sin justificar; esfuerzo de muestreo no reportado; listados copiados de bibliografía; **usar la lista equivocada** si la NOM-059 se actualizó (POR CONFIRMAR estatus 2026).

#### A-5 · Hidrología (cuencas y acuíferos CONAGUA)
- **Qué es:** agua superficial y subterránea del sitio.
- **Formato:** SHP de cuencas/acuíferos + disponibilidad DOF.
- **Elabora / firma:** consultor ambiental/hidrólogo.
- **Sirve para:** MIA cap. IV (abiótico) y V (impacto al agua); ERA (cuerpos receptores de derrames).
- **Se transforma en:** → cuenca y acuífero del proyecto → disponibilidad (653 acuíferos, 757 cuencas) [F15] → vulnerabilidad y medidas.
- **Fuente gratuita:** acuerdos CONAGUA de disponibilidad (DOF) [F15]; método NOM-011-CONAGUA-2015 [F16]; zonas de disponibilidad DOF 31/03/2023 [F15].
- **Errores típicos:** citar disponibilidad desactualizada; no identificar escurrimientos intermitentes atravesados por ductos.

#### A-6 · Edafología
- **Qué es:** tipos de suelo del sitio.
- **Formato:** SHP INEGI 1:250 000 + perfiles en campo.
- **Sirve para:** MIA cap. IV; ERA (infiltración de derrames).
- **Fuente gratuita:** INEGI (conjunto edafológico — **POR CONFIRMAR** serie vigente).
- **Errores típicos:** solo dato de gabinete.

#### A-7 · Geología, geomorfología y riesgos geológicos
- **Qué es:** sustrato, fallas, sismicidad.
- **Formato:** SHP INEGI/SGM + mecánica de suelos.
- **Sirve para:** MIA cap. IV; ERA (eventos externos: sismo, hundimiento).
- **Fuente gratuita:** INEGI, Servicio Geológico Mexicano, Atlas Nacional de Riesgos CENAPRED (**POR CONFIRMAR** URLs vigentes).
- **Errores típicos:** omitir riesgos naturales del sitio como iniciadores de escenarios.

#### A-8 · Clima
- **Qué es:** temperatura, lluvia, viento históricos.
- **Formato:** normales climatológicas por estación (CSV/PDF).
- **Sirve para:** MIA cap. IV; ERA/ARSH (condiciones meteorológicas del modelado, ver R-2).
- **Fuente gratuita:** SMN-CONAGUA: archivo desde 1900, ~5 500 estaciones, normales y estadísticas [F22]; base ERIC [F22].
- **Errores típicos:** estación lejana o con serie incompleta; clima de Köppen sin modificación García.

#### A-9 · ANP y sitios Ramsar
- **Qué es:** áreas protegidas y humedales internacionales.
- **Formato:** SHP de polígonos.
- **Sirve para:** MIA cap. III (vinculación con decreto y programa de manejo).
- **Se transforma en:** → distancia/intersección → si intersecta, cumplir zonificación del programa de manejo.
- **Fuente gratuita:** CONANP (capas de ANP) y Convención Ramsar (lista oficial) — **POR CONFIRMAR** URLs; validar en SIGEIA [F23].
- **Errores típicos:** omitir ANP estatales/municipales; no revisar el programa de manejo.

#### A-10 · Ordenamientos ecológicos (POEGT/POER/POEL)
- **Qué es:** UGA y criterios ecológicos aplicables.
- **Formato:** decreto + SHP de UGA.
- **Sirve para:** MIA cap. III (Reg. MEIA art. 12-III) [F1].
- **Se transforma en:** → UGA donde cae el polígono → política (aprovechamiento/conservación…) → criterio por criterio, argumentar **compatibilidad**.
- **Fuente gratuita:** visor de ordenamientos ecológicos de SEMARNAT [F23]; periódicos oficiales estatales.
- **Errores típicos:** vinculación "genérica" sin analizar cada criterio; olvidar el POEL municipal o su actualización.

#### A-11 · Planes/programas de desarrollo urbano
- **Qué es:** zonificación urbana vigente.
- **Formato:** PDF/plano del periódico oficial.
- **Sirve para:** MIA cap. III; ERA (usos colindantes).
- **Fuente gratuita:** periódicos oficiales estatales/municipales (**POR CONFIRMAR** por municipio).
- **Errores típicos:** citar programa abrogado.

#### A-12 · Compatibilidad / licencia de uso de suelo municipal
- **Qué es:** constancia municipal del uso permitido.
- **Formato:** oficio municipal.
- **Elabora / firma:** autoridad municipal.
- **Sirve para:** MIA cap. III (regulación de uso de suelo) [F1]; insumo frecuente en permisos CNE (**POR CONFIRMAR**).
- **Errores típicos:** constancia vencida o para un predio/superficie distinta.

### C. Riesgo

#### R-1 · Inventario de sustancias vs. cantidades de reporte
- **Qué es:** cantidad máxima almacenada por sustancia.
- **Formato:** XLSX (sustancia, CAS, estado, capacidad, inventario máximo).
- **Elabora / firma:** consultor de riesgo con datos de ingeniería.
- **Sirve para:** determinar si es **actividad altamente riesgosa** → obliga ERA (LGEEPA art. 30) [F25] y PPA (art. 147) [F4][F25]; ARSH; SASISOPA.
- **Se transforma en:** → comparación con cantidad de reporte (1er listado tóxicas, 28/03/1990; 2º listado inflamables/explosivas, 04/05/1992) [F9][F10] → decisión de trámite.
- **Fuente gratuita:** DOF (SIDOF) y copias estatales de los listados [F9][F10]. Nota: los listados no se han revisado en ~30 años [F11].
- **Errores típicos:** sumar mal inventarios de varios tanques; olvidar sustancias auxiliares (cloro, amoniaco, odorizante); declarar capacidad nominal distinta al permiso.

#### R-2 · Datos meteorológicos para ALOHA/PHAST
- **Qué es:** viento, estabilidad, temperatura, humedad.
- **Formato:** tabla por escenario (velocidad, dirección, clase de estabilidad Pasquill, T, HR).
- **Elabora / firma:** consultor de riesgo.
- **Sirve para:** ERA/ARSH (modelado de consecuencias).
- **Se transforma en:** → dos condiciones típicas (peor caso: 1.5 m/s, estabilidad F; caso promedio: viento dominante del sitio — **POR CONFIRMAR** si la guía ASEA fija valores) → radios.
- **Fuente gratuita:** SMN-CONAGUA [F22]; rosa de vientos de estación cercana (**POR CONFIRMAR** disponibilidad).
- **Errores típicos:** no justificar la estación usada; usar un solo caso meteorológico.

#### R-3 · Censo de receptores vulnerables (DENUE)
- **Qué es:** escuelas, hospitales, guarderías cercanas.
- **Formato:** CSV/SHP con SCIAN y coordenadas.
- **Fuente gratuita:** DENUE INEGI, descarga masiva por estado/municipio/localidad, basado en Censos Económicos 2024 [F14].
- **Sirve para:** ERA/ARSH (receptores dentro de zonas de alto riesgo y amortiguamiento); SASISOPA (plan de respuesta a emergencias, comunicación externa).
- **Se transforma en:** → filtro por códigos SCIAN (educación, salud, asistencia) → intersección con radios → tabla de receptores y distancias.
- **Errores típicos:** DENUE no cubre localidades rurales muy pequeñas [F14] → **verificar en campo**; no incluir receptores ambientales (cuerpos de agua, ANP).

#### R-4 · Población (Censo 2020 por AGEB/manzana)
- **Qué es:** habitantes por manzana urbana.
- **Formato:** CSV + cartografía del Marco Geoestadístico.
- **Fuente gratuita:** INEGI, descarga masiva [F14] (resultados por AGEB/manzana — **POR CONFIRMAR** ruta exacta).
- **Sirve para:** ERA/ARSH (población expuesta por escenario).
- **Se transforma en:** → población dentro de cada radio → severidad de consecuencias.
- **Errores típicos:** manzanas rurales sin dato (usar localidad); no considerar población flotante.

#### R-5 · Estudio HAZOP / What-If / LOPA (producto intermedio)
- **Qué es:** identificación sistemática de peligros.
- **Formato:** hojas de trabajo + lista de asistentes y firmas.
- **Elabora / firma:** equipo multidisciplinario con líder facilitador; métodos reconocidos: HAZOP, What-If/Checklist, FMEA [F6].
- **Sirve para:** ARSH (núcleo); ERA; SASISOPA (identificación de peligros y evaluación de riesgos) [F8]; análisis de riesgo de proceso NOM-028-STPS-2012 [F12].
- **Errores típicos:** HAZOP sin DTI vigente; sin evidencia de participación; recomendaciones sin seguimiento.

### D. Administrativos

#### D-1 · Acta constitutiva
- **Qué es:** existencia legal de la empresa.
- **Formato:** PDF de escritura con datos registrales.
- **Elabora / firma:** notario público.
- **Sirve para:** MIA cap. I (datos del promovente) [F1]; todos los trámites.
- **Errores típicos:** objeto social que no incluye la actividad; sin inscripción en Registro Público.

#### D-2 · Poder del representante legal
- **Qué es:** facultades del firmante.
- **Formato:** escritura notarial + identificación oficial.
- **Errores típicos:** poder para pleitos y cobranzas sin actos de administración; poder vencido o revocado.

#### D-3 · RFC / constancia de situación fiscal
- **Formato:** PDF SAT reciente.
- **Errores típicos:** domicilio fiscal o razón social distinta al acta.

#### D-4 · Título/permiso (CNE ex-CRE, SENER)
- **Qué es:** habilita la actividad regulada.
- **Formato:** resolución/título PDF.
- **Elabora / firma:** CNE (desde 2025 sustituye a la CRE) o SENER [F21]; Ley del Sector Hidrocarburos DOF 18/03/2025 [F20].
- **Sirve para:** SASISOPA (alcance por instalación); MIA/ERA (descripción de actividad y capacidad).
- **Errores típicos:** capacidad del permiso ≠ capacidad en MIA/ARSH; citar a la CRE o la Ley de Hidrocarburos abrogada en documentos nuevos sin explicar la transición.

#### D-5 · Pago de derechos (LFD)
- **Qué es:** comprobante de pago e5cinco.
- **Formato:** PDF con cadena de dependencia.
- **Fuente:** LFD art. 194-H (impacto ambiental, por niveles mínimo/medio/alto) [F19]; cuotas 2026 actualizadas por inflación — **POR CONFIRMAR** montos.
- **Errores típicos:** nivel de complejidad mal elegido; pago con cuota de año anterior; **causa común de prevención**.

#### D-6 · Responsivas técnicas
- **Qué es:** declaración del responsable del estudio.
- **Formato:** carta firmada (bajo protesta de decir verdad).
- **Sirve para:** MIA (responsable del estudio, Reg. MEIA art. 12-I) [F1]; ERA/ARSH; SASISOPA.
- **Errores típicos:** firma de quien no elaboró; falta la leyenda de veracidad (**POR CONFIRMAR** texto exacto exigido por ASEA).

#### D-7 · Cédulas profesionales
- **Formato:** PDF/consulta del Registro Nacional de Profesionistas.
- **Errores típicos:** profesión no afín al capítulo firmado; cédula ilegible.

---

## 3. Diagrama de flujo (texto): de insumos a documento final

```
[ADMINISTRATIVOS]  acta · poder · RFC · título CNE/SENER · pago LFD · responsivas · cédulas
        │
        ▼
  Cap. I MIA (promovente/responsable)  ·  Portada y anexos legales ERA/ARSH/SASISOPA
        │
[INGENIERÍA]                                         [TERRITORIO]
memoria · DFP · balance · plot plan                  polígono UTM/KML (fuente única)
DTI · hojas de datos · HDS · filosofía               │
SCI/ESD · clasificación áreas · isométricos          ├─► cruce SIG: USV Serie VII · edafología · geología
        │                                            │            cuencas/acuíferos CONAGUA · clima SMN
        ├─► MIA cap. II (descripción)                │            ANP · Ramsar · POEGT/POEL · PDU · uso de suelo
        │                                            │
        ├─► R-1 inventario × cantidad de reporte     ├─► MIA cap. III (vinculación) y cap. IV (sistema ambiental, SAR)
        │       │                                    │
        │       └─ ¿≥ cantidad de reporte? ── sí ──► ERA + PPA obligatorios
        │                                            │
        ├─► DTI → nodos HAZOP → desviaciones → causas/consecuencias/salvaguardas
        │       → escenarios (peor caso / alternativo) → jerarquización (matriz de riesgo)
        │       → término fuente (balance, isométricos, HDS) + meteorología SMN
        │       → ALOHA/PHAST → radios (térmico, sobrepresión, tóxico)
        │       → mapa de afectación (plot plan + polígono)
        │       → intersección con DENUE + Censo AGEB/manzana → receptores y población expuesta
        │       → riesgo residual + recomendaciones
        │                 │
        │                 ├─► ERA (con MIA)  ·  ARSH  ·  MIA cap. V–VI (impactos por accidente y medidas)
        │                 └─► SASISOPA: identificación de peligros, emergencias, integridad mecánica,
        │                               control de actividades, competencia, auditorías
        │
        └─► flora/fauna NOM-059 + USV → matriz de impactos (cap. V) → medidas (cap. VI)
                → pronósticos y alternativas (cap. VII) → anexos y metodologías (cap. VIII)

[CONTROL DE CALIDAD O.M.E.G.A.]  cruce automático: coordenadas · superficies · capacidades ·
   inventarios · TAG de equipos · fechas de revisión · firmas/cédulas · autoridad vigente (CNE/SENER/ASEA)
        │
        ▼
  DOCUMENTO FINAL (MIA-P + ERA · ARSH · SASISOPA) listo para ingreso
```

---

## 4. Errores transversales que más provocan prevención o rechazo

- → **Incongruencia entre documentos** (coordenadas, superficie, capacidad, inventario). Regla O.M.E.G.A.: una sola tabla maestra.
- → **Vinculación jurídica superficial** (cap. III): no analizar criterio por criterio el POET/POEL, ANP y PDU [F1].
- → **Normas o autoridades obsoletas**: Ley de Hidrocarburos abrogada [F20], CRE extinta [F21], NOM-059 posiblemente actualizada [F17].
- → **Insumos sin firma, sin cédula o de profesión no afín.**
- → **Pago de derechos mal calculado** [F19].
- → **Datos de gabinete sin verificación en campo** (USV 1:250 000, DENUE sin localidades pequeñas) [F13][F14].
- → **Modelado sin trazabilidad**: escenarios sin vínculo a nodos HAZOP o meteorología sin justificar.
- → **Planos ilegibles** (escaneos) — crítico para O.M.E.G.A. mientras ingiere PDF/imagen.

---

## 5. Tabla de fuentes

| F# | Fuente | Tipo | URL |
|---|---|---|---|
| F1 | Reglamento de la LGEEPA en materia de Evaluación del Impacto Ambiental, art. 12 (MIA-P) y art. 17 | Reglamento federal (copia de consulta) | https://mley.mx/Reg_LGEEPA_MEIA/articulo/12/ · https://paot.org.mx/centro/reglamentos/fed/pdf/2019/RGTO_LGEEPA_%20EVAL_IMPACTO_AMB_31_10_2014.pdf |
| F2 | Formatos FF-SEMARNAT-117/118 (VUCEM), resumen de la MIA-P | Formato oficial | https://ventanillaunica.economia.gob.mx/media/Formato%20FF-SEMARNAT-117.pdf |
| F3 | Guías SEMARNAT MIA Regional (dic-2019; ene-2022) | Guía oficial | https://dsiappsdev.semarnat.gob.mx/formatos/DGIRA/Guia_MIA-R-DIC-2019.pdf · https://www.gob.mx/cms/uploads/attachment/file/698811/Guia_MIA-Regional-enero-2022.pdf |
| F4 | ASEA, Manual de procedimientos Riesgo Ambiental (07/11/2023): UGI-RA-PR-01 "Evaluar la solicitud de riesgo ambiental (ERA o PPA)" | Manual oficial ASEA (visto vía buscador) | https://www.gob.mx/cms/uploads/attachment/file/876787/MP_Riesgo_Ambiental__07112023_validado.pdf |
| F5 | ASEA, Manual de modificación a proyectos autorizados de impacto ambiental (08/12/2023), trámite ASEA-00-039 | Manual oficial ASEA | https://www.gob.mx/cms/uploads/attachment/file/881893/Manual_de_Modificacion_a_proyectos_a_autorizados_de_impacto_ambiental__08.12.2023.pdf |
| F6 | Guía para la Elaboración del Análisis de Riesgo para el Sector Hidrocarburos (ASEA, ago-2020), citada por fuentes secundarias (CDMX; CIATEQ) | Guía ASEA (secundaria) | https://mitienditavirtual.finanzas.cdmx.gob.mx/storage/20312/ARSH.pdf · https://ciateq.repositorioinstitucional.mx/jspui/bitstream/1020/542/1/Uso%20de%20la%20metodologia%20HAZOP.pdf |
| F7 | DOF: definición de ARSH | DOF | https://dof.gob.mx/nota_detalle_popup.php?codigo=5554913 |
| F8 | DACG SASISOPA (DOF 13/05/2016) y análisis | DOF / secundaria | https://faolex.fao.org/docs/pdf/mex157920.pdf · https://www.haynesboone.com/news/alerts/guidelines-for-administration-systems.pdf |
| F9 | Primer listado de actividades altamente riesgosas (DOF 28/03/1990) | DOF | https://sidof.segob.gob.mx/notas/getNewsletter/28-03-1990/Matutina/200181 · https://transparencia.info.jalisco.gob.mx/sites/default/files//Primer%20Listado%20de%20Actividades%20Riesgosas.pdf |
| F10 | Segundo listado de actividades altamente riesgosas (DOF 04/05/1992) | DOF | https://sidof.segob.gob.mx/notas/getNewsletter/04-05-1992/Matutina/200897 · https://transparencia.info.jalisco.gob.mx/sites/default/files//Segundo%20Listado%20de%20Actividades%20Altamente%20Riesgosas.pdf |
| F11 | CENAPRED, proyecto de recomendación AEGL (listados sin revisión ~30 años) | Oficial | https://www1.cenapred.unam.mx/DIR_SERVICIOS_TECNICOS/SANI/CCAQ/250/ProyectoRecomendacionAegl_B.docx |
| F12 | NOM-028-STPS-2012 (seguridad en procesos con sustancias químicas) | NOM | https://www.gob.mx/cms/uploads/attachment/file/680134/NOM-028-STPS-2012.pdf |
| F13 | INEGI, Uso del suelo y vegetación 1:250 000 Serie VII; metadatos IDEFOR | Oficial | https://inegi.org.mx/contenidos/temas/usosuelo/doc/USV_250K_SVII.pdf · https://idefor.cnf.gob.mx/layers/geonode%3Acdv_usuev250svii_cnal_wgs84/pdf_metadata_layer |
| F14 | INEGI, Descarga masiva y DENUE (Censos Económicos 2024) | Oficial | https://inegi.org.mx/app/descarga/ · https://inegi.org.mx/app/mapa/denue/ |
| F15 | CONAGUA, disponibilidad media anual (653 acuíferos; 757 cuencas); zonas de disponibilidad DOF 31/03/2023 | DOF | https://sidof.segob.gob.mx/notas/5708074 · https://dof.gob.mx/nota_detalle.php?codigo=5684460&fecha=31/03/2023 |
| F16 | NOM-011-CONAGUA-2015 (método de disponibilidad) | NOM | https://platiica.economia.gob.mx/normalizacion/nom-011-conagua-2015/ |
| F17 | PROY-NOM-059-SEMARNAT-2025 (14/06/2025), resumen Holland & Knight | Secundaria | https://www.hklaw.com/-/media/files/insights/publications/2025/06/mexicoenvironmentalinsights_june2025.pdf |
| F18 | NOM-001-SEDE-2012 (DOF 29/11/2012), estatus vigente | NOM | https://sidof.segob.gob.mx/notas/docFuente/5280615 · https://platiica.economia.gob.mx/normalizacion/nom-001-sede-2012/ |
| F19 | Ley Federal de Derechos art. 194-H; aviso de derechos de impacto ambiental 2023 | Ley / aviso | https://mley.mx/LFD/articulo/194-h/ · https://www.gob.mx/cms/uploads/attachment/file/872961/Derechos-Impacto_Ambiental_2023.pdf |
| F20 | Ley del Sector Hidrocarburos (DOF 18/03/2025), abroga Ley de Hidrocarburos | Ley | https://www.diputados.gob.mx/LeyesBiblio/ref/lsh.htm |
| F21 | CNE sustituye a la CRE (2025) | Secundaria (prensa/despachos) | https://www.razon.com.mx/negocios/2025/05/21/entra-en-funciones-nueva-comision-nacional-de-energia-en-sustitucion-de-la-cre/ · https://cms.law/en/mex/publication/realignment-of-responsibilities-between-sener-and-the-cne-publication-of-internal-regulations |
| F22 | SMN-CONAGUA, estaciones climatológicas y normales; manual ERIC | Oficial / secundaria | https://www.gob.mx/cms/uploads/attachment/file/449572/12.__EstacionesMeteorol_gicas_RH.pdf |
| F23 | SIGEIA (SEMARNAT) y visor de ordenamientos ecológicos | Oficial (referencia indirecta) | https://www.gob.mx/cms/uploads/attachment/file/829007/TEMARIOS_CONVOCATORIA_09-2023.pdf |
| F24 | NRF-036-PEMEX-2003, clasificación de áreas peligrosas | Norma de referencia | (copia pública) https://llamados.ancap.com.uy/docs_concursos/ARCHIVOS/2%20LLAMADOS%20FINALIZADOS/2011/REF%2046_2011%20TECNICO%20AYUDANTE%20MANTENIMIENTO%20E%20INGENIERIA/08%20-%20MATERIAL%20DE%20ESTUDIO/CONOCIMIENTOS%20GENERALES/SEGURIDAD%20INDUSTRIAL/AREAS_PELIGROSAS_NRF-036-PEMEX-2003.PDF |
| F25 | LGEEPA (texto vigente, Cámara de Diputados): arts. 28, 30, 145–147 | Ley | https://www.diputados.gob.mx/LeyesBiblio/pdf/LGEEPA.pdf |

---

## 6. POR CONFIRMAR

1. **Guía ASEA de MIA-P sector hidrocarburos** (versión vigente y capítulos exigidos): no se localizó; gob.mx/asea no accesible desde esta sesión.
2. **Guía ARSH ASEA (ago-2020)**: confirmar que sigue vigente a dic-2026 y su índice exacto (planos y anexos obligatorios, umbrales de radios, criterios de frecuencia) [F6].
3. **Guía/criterios ASEA para ERA** (¿niveles 0–3 heredados de SEMARNAT?) y umbrales de zona de alto riesgo/amortiguamiento (térmico kW/m², sobrepresión psi, tóxico IDLH/AEGL).
4. **DACG SASISOPA texto consolidado** tras sus modificaciones; número de elementos y anexos; adecuación a la Ley del Sector Hidrocarburos 2025 [F8][F20].
5. **Estatus final de NOM-059** (¿se publicó NOM-059-SEMARNAT-2025 definitiva?) [F17].
6. **Cuotas LFD 2026** del art. 194-H y derecho por estudio de riesgo [F19].
7. **Fechas exactas de los listados** de actividades altamente riesgosas (una fuente da 18/03/1990 vs. 28/03/1990) [F9].
8. **URLs oficiales** de capas CONANP (ANP), Ramsar, edafología/geología INEGI, Atlas Nacional de Riesgos, Censo 2020 por AGEB/manzana.
9. **Exigencia de simbología/estándar en DTI** (ISA 5.1) y de **códigos de diseño** (ASME) por tipo de instalación.
10. **Papel de Terceros Autorizados ASEA** en integridad mecánica y dictámenes por tipo de instalación.
11. **Datos meteorológicos de referencia** (peor caso 1.5 m/s, estabilidad F) si la guía ASEA los fija.
12. **NOM-018-STPS-2015** como referencia de HDS; aceptación de bases externas (CAMEO, GBIF/Naturalista) como evidencia.
13. Estatus de **PROY-NOM-001-SEDE-2018** (¿sustituyó a la 2012?) [F18].

---

## 7. Versión para escuchar

La idea central es sencilla. Los tres documentos, la manifestación de impacto ambiental, el análisis de riesgo y el sistema de administración, se alimentan de los mismos tres grupos de insumos, y casi todos los rechazos vienen de que esos insumos no coinciden entre sí.

El primer grupo es la ingeniería. La memoria descriptiva cuenta qué es el proyecto. Los diagramas de flujo y los diagramas de tubería e instrumentación muestran cómo se mueve el producto. Con esos diagramas se arma el estudio de peligros: se divide la planta en nodos, se buscan desviaciones como más presión o menos flujo, y de ahí salen los escenarios de accidente. Con el balance de materia, las hojas de seguridad y los datos del clima se modelan esos escenarios en programas como ALOHA, y se obtienen radios de afectación que se dibujan sobre el plano de localización.

El segundo grupo es el territorio. Todo parte de las coordenadas del polígono. Con ellas se cruzan las capas oficiales: vegetación de INEGI serie siete, cuencas y acuíferos de CONAGUA, áreas naturales protegidas, sitios Ramsar, ordenamientos ecológicos y planes urbanos. Eso llena los capítulos de vinculación y de sistema ambiental de la manifestación. Los estudios de flora y fauna se revisan contra la norma cero cincuenta y nueve, que tiene un proyecto de actualización de 2025 que hay que confirmar.

El tercer grupo son las personas. El directorio de unidades económicas de INEGI ubica escuelas y hospitales, y el censo por manzana dice cuánta gente vive dentro de cada radio. Así un radio se convierte en población expuesta.

Hay un filtro clave: si la cantidad almacenada de una sustancia supera la cantidad de reporte de los listados de 1990 y 1992, la actividad es altamente riesgosa y se necesita estudio de riesgo ambiental y programa de prevención de accidentes.

También cambió el marco legal. Desde marzo de 2025 rige la Ley del Sector Hidrocarburos y la Comisión Nacional de Energía sustituyó a la Comisión Reguladora. Los documentos nuevos deben citar eso.

Lo administrativo cierra el expediente: acta, poder, RFC, permiso, pago de derechos, responsivas y cédulas.

La regla para O.M.E.G.A. es una sola fuente de verdad: mismas coordenadas, mismas capacidades y mismo inventario en todos los documentos.

El siguiente paso es revisar la lista de pendientes por confirmar y conseguir en PDF las guías vigentes de la ASEA.
