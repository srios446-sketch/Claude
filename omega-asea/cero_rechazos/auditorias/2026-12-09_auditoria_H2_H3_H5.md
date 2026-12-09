## Reporte de auditoría H2 / H3 / H5 (lectura de código; no se ejecutó nada; no se abrieron fuentes oficiales: los umbrales y el mapeo se contrastaron con omega-asea/ ya verificado)

### Veredicto
| Hito | Estado | Confianza | Bloqueadores P0/P1 |
|---|---|---|---|
| H2 ingesta + expediente | PASA | media | 0 |
| H3 puente PHAST/EFFECTS + verificador | INCOMPLETO | media | 0 (Anexo 2 no verificado contra la guía) |
| H5 SASISOPA | FALLA | alta | 3 |

Alcance H2: leí consolidacion.py, __init__.py, io.py. NO leí pdf/word/excel/kml/shp/tablas/texto/coordenadas/unidades.py: sin evidencia sobre validaciones de entrada por extractor.

### Requisitos
| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| H2-1 | Nunca sobrescribir dato confirmado [CLAUDE/Plan] | VERIFICADO | consolidacion.py:235-243 (si actual existe y difiere -> conflicto, no se aplica); solo `resolver_conflicto` cambia valor |
| H2-2 | Procedencia conservada | VERIFICADO | consolidacion.py:239,270 (fuentes acumuladas, deduplicadas) |
| H2-3 | Validación de entrada | PARCIAL | consolidar valida con pydantic (l.262-268); errores de lectura atrapados (__init__.py:32). Extractores no leídos |
| H2-4 | Guardado sin pérdida | VERIFICADO | io.py:15-26 escritura atómica |
| H3-1 | Umbrales Tabla 31 (5/1.4 kW/m², 1/0.5 psi, IDLH/TLV) | VERIFICADO | resultados.py:18-20, radios.py:15-17 coinciden con fundamentos.md:183-189 |
| H3-2 | Ningún radio sin HITL 3 | VERIFICADO | radios.py:35-38, verificador.py:217, resultados.py:95-99; el único camino a confirmado=True es `importar` |
| H3-3 | Formato Anexo 2 | PARCIAL | ver sección "Anexo 2" abajo: no coincide (faltan, sobran y cambian unidades) |
| H3-4 | Escenarios peor caso / 20 % / alternos; 1.5 m/s A-B/F | VERIFICADO | escenarios.py:18,76-80 vs pipeline_ARSH/resumen.md |
| H5-1 | 18 elementos Ley ASEA art. 13 | VERIFICADO | catalogo.json 18 elementos, mapeo al Anexo I coincide con pipeline_SASISOPA.md §2.1 |
| H5-2 | Régimen industrial vs comercial | PARCIAL | generador.py:20-21; comercial cita genérico "Anexo II columna A" en los 18 elementos |
| H5-3 | Documento puente (Anexo II) | FALTANTE | no se genera; pipeline lo marca FALTA (S4) y causas_rechazo #21 |
| H5-4 | ARSH < 5 años (elemento III, causa #20) | FALTANTE | `_verificar` no comprueba fecha del ARSH |
| H5-5 | Sin placeholders | VERIFICADO | generador.py:22,164-166 |

### Verificación de citas
Muestra: 6 (Tabla 31 en 3 archivos, F18 Anexo I mapeo, F21 art. 13, F19 art. 8). 0 fallidas contra omega-asea/ (no abrí DOF: no fue necesario para P0/P1 encontrados). La sección Anexo 2 sí se verificó abriendo la guía [F12] (PDF 002, 49 pp.).

### Hallazgos
- → **[P1] H5** Matriz xlsx y docx traen texto de duda para ingreso: catalogo.json:6 "apartado por elemento: a verificar por el responsable (HITL 4)" se vuelca a la matriz (generador.py:149,181). PROHIBIDOS no lo detecta — corrección: en catalogo.json fijar el apartado exacto de F19 por elemento (leer el Anexo II) o bloquear `regimen="comercial"` hasta entonces; añadir "a verificar" a PROHIBIDOS (generador.py:22).
- → **[P1] H5** Falta documento puente (industrial): prevención/desechamiento (causas_rechazo #21) — corrección: generar hoja "Documento puente" en generador.py a partir de catalogo.json (elemento -> Anexo I -> documento) o declarar el paquete "no ingresable" en el reporte.
- → **[P1] H5** No se valida vigencia del ARSH (<5 años) ni el alcance, causa de negativa #20 — corrección: campo fecha_arsh en expediente/modelo.py y chequeo en `_verificar` (generador.py:40).
- → **[P2] H5** No hay detector de nombres de otro cliente (causas #22) ni coherencia régimen vs `tipo_instalacion` — corrección: en `generar_paquete` rechazar combinación inconsistente.
- → **[P2] H5** `permisos[].vigencia` solo se exige presente, no vigente a la fecha — corrección: comparar con `fecha` en `_verificar`.
- → **[P2] H3** `escenarios exportar` (comandos.py:22) regenera escenarios no-HZ y puede dejar resultados HITL 3 confirmados apuntando a escenarios cambiados o inexistentes; `radios()` no cruza con `exp.escenarios` — corrección: en `radios()` y `verificar` descartar/avisar resultados cuyo escenario no exista o haya cambiado (guardar hash de entradas al confirmar).
- → **[P2] H3** `PROPIEDADES` marcadas PORCONFIRMAR se usan para producir comparaciones (verificador.py:25-29,190); solo asesora, pero sin aviso en la salida — corrección: añadir "constantes sin confirmar" a `Comparacion.modelo` o `cmd_verificar`.
- → **[P2] H2** `resolver_conflicto` no valida `persona` vacía ni índice negativo/fuera de rango (consolidacion.py:288-299; opcion=-1 elige la última) — corrección: `if not persona.strip(): raise`; `0 <= opcion < len(opciones)`.
- → **[P3] H3** `validar` acepta "inf" (resultados.py:79); docstring de escenarios dice "ruptura total en recipientes" como alterno pero no se genera (escenarios.py:80). Distancia del charco medida desde el centro vs PHAST desde el borde (verificador.py:105).

### Pre-mortem (5 escenarios)
1. SASISOPA industrial previenen por falta de documento puente: NO cubierto (H5-3).
2. Negativa por ARSH vencido enlazado en elemento III: NO cubierto.
3. SASISOPA comercial rechazado por apartado equivocado por elemento: NO cubierto.
4. ARSH con radios de un escenario editado tras HITL 3: NO cubierto (P2).
5. Dato confirmado del cliente pisado por un PDF nuevo: cubierto (conflicto).

### POR CONFIRMAR pendientes
catalogo.json:6 (comercial); escenarios.py (EXTRA: plantilla PHAST, altura de descarga, temp/HR/rugosidad); verificador.py PROPIEDADES. Los de escenarios y verificador son hojas de captura/ayuda, no documentos de ingreso; el de catalogo.json sí llega a la matriz de ingreso.

### Preguntas abiertas
- Extractores de H2 no leídos (pdf, word, excel, kml, shp, tablas): ¿rechazan coordenadas fuera de México, unidades ambiguas?
- ¿Modelo valida referencia resultado->escenario? No lo leí.

### Recomendación
H2 APROBAR (con P2); H3 PEDIR CAMBIOS (Anexo 2, abajo, más P2); H5 PEDIR CAMBIOS (3 P1).

---

## Anexo 2 (contraste de columnas con la Guía ARSH, julio 2020) [F12]

Fuente abierta por el auditor: https://www.gob.mx/cms/uploads/attachment/file/1059308/002_GU_A_ARSH.pdf (portada "JULIO DE 2020", 49 pp.). Páginas vistas: 1-3 (índice) y 39-43.

**Aclaración de alcance:** el índice (p. 3) titula el Anexo 2 "Datos de especificación de Escenarios de Riesgos" (pp. 39-40); NO es un "formato de radios". Los radios están en la sección VI del Anexo 2 (p. 40, "Resumen de resultados (radios de afectación)") y en el Anexo 4 (pp. 42-43, planos). El Anexo 3 (p. 41) es derrame, fuera de alcance.

**Estructura del Anexo 2 (p. 39):** I Datos generales; II Datos del escenario; III Sustancia(s); IV Condiciones de confinamiento y liberación; V Condiciones atmosféricas y suelo; VI (p. 40) Resumen de resultados.

### A. escenarios.py (COLUMNAS l.23-31, EXTRA l.32-36) vs Anexo 2 pp. 39-40

**Otra unidad o nombre**
| escenarios.py | Anexo 2 | Pág. |
|---|---|---|
| "ID escenario" | "Clave" | 39 (II) |
| "Tipo de escenario" (peor_caso/mas_probable/alterno) | "Tipo de Caso": Peor Caso / Caso Más Probable / Caso Alterno | 39 (II) |
| "Sustancia / mezcla (composición: POR CONFIRMAR)" | "Nombre de la sustancia" (el encabezado arrastra texto POR CONFIRMAR) | 39 (III) |
| "Presión de operación (kPa)" | "Presión (kg/cm², psia, Pa, bar)": kPa no está en la lista; convertir | 39 (IV) |
| "Inventario liberable (kg)" | "Inventario fugado (kg)" (unidad igual, nombre distinto) | 39 (IV) |
| "Diámetro de fuga (mm)" | "Diámetro (cm o plg)" del orificio: mm no está permitido | 39 (IV) |
| "Tiempo de fuga (min)" | "Tiempo estimado de liberación (s)": min vs s | 39 (IV) |
| "Estado físico" (un valor) | Estado físico Líquido/Vapor/Líquido-Vapor, separado "En el recipiente" y "En el punto de fuga" | 39 (IV) |
| EXTRA "Viento (m/s)", "Estabilidad día/noche" | "Direcciones dominantes y velocidad del viento", "Estabilidad atmosférica" (falta dirección) | 39 (V) |
| EXTRA "T aire / HR / rugosidad / dique" (celda única, valor POR CONFIRMAR) | 4 renglones separados: Temperatura atmosférica (°C), % humedad relativa, Tipo de suelo (rugosidad), y Dique área (m²) en IV | 39 (IV, V) |
| EXTRA "Altura y dirección de la descarga" (POR CONFIRMAR) | "Elevación del punto de liberación (m)" y "Dirección de la fuga" (vertical/horizontal/hacia abajo/golpea contra/inclinada en grados) | 39 (IV) |
| EXTRA "Niveles de interés" | VI: 12.5–37.5 / 5.0 / 1.4 kW/m²; 3–10 / 1.0 / 0.5 psi; IDLH, TLV | 40 (VI) |
| EXTRA "Software de Simulación", "Modelos a correr" | "Software de Simulación"; "Modelo(s) empleado(s)": jet fire, BLEVE/fire ball, pool fire, flash fire, CVCE, UVCE, explosión física, nube tóxica | 39 (I, II) |

**Sobran (no existen en el Anexo 2)**
- → `tag` ("Equipo (TAG)") — p. 39 no tiene campo de equipo (podría ir en "Descripción").
- → `cas` ("CAS") — p. 39 III no lo pide.
- → `diametro_equivalente_mm` y `orificio_pct` — el Anexo pide el diámetro final del orificio, no el equivalente ni el %.
- → `diametro_charco_m` — no aparece en el Anexo (el charco solo figura como modelo, p. 39 II).
- → EXTRA "Formato de importación PHAST/EFFECTS" (POR CONFIRMAR) — no es campo de la guía.

**Faltan (están en el Anexo 2 y no se exportan)**
- → I (p. 39): Elaboró, Fecha, Proyecto.
- → II (p. 39): Descripción; "Región de Riesgo del Caso alterno" (No Tolerable / ALARP / Tolerable).
- → III (p. 39): composición por componente (% mol, % peso, % vol), LFL %, UFL %, IDLH ppm, TLV (TWA) ppm, TLV (STEL) ppm, densidad (kg/L o kg/m³), presión de vapor.
- → IV (p. 39): tipo de recipiente (cilindro: altura/diámetro m; esfera: diámetro m; tubería: longitud m, diámetro m o plg; otro: dimensiones); flujo en tubería (m³/h o L/h, condición estándar o normal); tipo de fuga (orificio, falla catastrófica/ruptura total, válvula de alivio, cizalla de tubería, otro); tipo de superficie (tierra seca, húmeda, concreto, otro); área del orificio (cm² o plg²); coeficiente de pérdida del orificio; altura hidráulica (m); dirección de la fuga; tipo de liberación (continua / masiva); tasa de liberación (kg/s).
- → V (p. 39): presión atmosférica (mmHg).
- → VI (p. 40): resumen de resultados por modelo (ver B).

### B. resultados.py (COLUMNAS l.18) vs Anexo 2 sección VI, p. 40 (y Anexo 4 pp. 42-43)

Anexo 2 VI (p. 40): toxicidad IDLH / TLV₁₅ₘᵢₙ / TLV₈ₕ (ppm, radio en m); radiación (kW/m², m): alto riesgo daño a equipos 12.5–37.5, alto riesgo 5.0, amortiguamiento 1.4; sobrepresión (psi, m): alto riesgo daño a equipos 3–10, alto riesgo 1.0, amortiguamiento 0.5; filas por modelo (jet fire, early/late pool fire, flash fire, BLEVE; early explosion UVCE/CVCE, late ignition UVCE/CVCE, BLEVE, explosión física).

| Tipo | Columna / dato | Detalle | Pág. |
|---|---|---|---|
| FALTA | radiación 12.5–37.5 kW/m² (alto riesgo a equipos) | resultados.py solo tiene 5 y 1.4 | 40; 42 |
| FALTA | sobrepresión 3–10 psi (alto riesgo a equipos) | solo tiene 1 y 0.5 | 40; 42 |
| FALTA | columna de modelo (jet fire, pool fire temprano/tardío, flash fire, BLEVE, UVCE/CVCE temprana/tardía, explosión física) | el Anexo da un radio por modelo y nivel; resultados.py da un solo valor por escenario | 40 |
| NOMBRE/UNIDAD | `tlv` | el Anexo separa TLV₁₅ₘᵢₙ y TLV₈ₕ; una sola columna `tlv` es ambigua (Anexo 4 p. 43: "TLV₈ₕ o TLV₁₅ₘᵢₙ" para amortiguamiento) | 40; 43 |
| NOMBRE | `idlh` | coincide en concepto ("Alto Riesgo" tóxico), pero el resultado es radio en m; la concentración "xxx ppm" no se captura | 40 |
| SOBRA | `unidad_distancia` (m/ft/km) | el Anexo reporta radios en m; es conversión interna, no campo de la guía (sin riesgo si se normaliza a m) | 40 |
| OK | rad 5 kW/m², rad 1.4, sob 1.0 psi, sob 0.5 psi | niveles y m coinciden (Anexo 4 p. 42 usa lb/plg² = psi) | 40; 42 |

### C. Hallazgos nuevos
- → **[P2] H3** Exportación de escenarios cubre ~14 de ~45 campos del Anexo 2 (faltan composición, tipo de recipiente, tipo de fuga, dirección, tipo de liberación, tasa, dique, presión atmosférica, datos generales) y usa kPa, mm y min no admitidos por el formato (p. 39) — evidencia: escenarios.py:23-36 vs Anexo 2 p. 39 — corrección: renombrar encabezados a los de la guía, convertir a unidades permitidas (bar o kg/cm², cm, s) y rotular la hoja "captura parcial; no sustituye el Anexo 2". Si se pretende ingresar como Anexo 2, sube a **P1**.
- → **[P2] H3** resultados.py omite los niveles de alto riesgo a equipos (12.5–37.5 kW/m²; 3–10 psi), el desglose por modelo y TLV₁₅ₘᵢₙ/TLV₈ₕ (Anexo 2 VI, p. 40): el ARSH con radios así quedaría con la tabla VI incompleta — corrección: agregar columnas `modelo`, `rad_12_5_37_5_kw_m2`, `sob_3_10_psi`, `tlv_15min`, `tlv_8h` y actualizar COLUMNAS/_CAMPOS y ResultadoConsecuencia.
- → **[P3]** El encabezado `Sustancia / mezcla (composición: POR CONFIRMAR)` llegaría a una hoja con texto de duda — corrección: encabezado "Nombre de la sustancia" y mover la composición a columnas propias.

### D. Pre-mortem Anexo 2
1. ASEA previene el ARSH: tabla VI sin radios de alto riesgo a equipos (12.5–37.5 kW/m², 3–10 psi): NO cubierto.
2. Prevención por radios sin identificar modelo (jet fire vs UVCE): NO cubierto.
3. Prevención por unidades fuera de formato (kPa, mm, min): NO cubierto.
4. Falta composición/LFL/UFL/IDLH/TLV de la sustancia en la hoja: NO cubierto.
5. Valor TLV sin precisar 8 h o 15 min: NO cubierto.

### E. Cambios exactos por archivo (no se editó código; solo este reporte)
- omega/omega/consecuencias/escenarios.py: encabezados COLUMNAS a nombres de la guía; unidades a bar o kg/cm², cm, s; quitar `cas`/`tag`/`diametro_equivalente_mm`/`orificio_pct` del Resumen o moverlos a hoja auxiliar; agregar columnas faltantes (sección A); quitar "POR CONFIRMAR" del encabezado de sustancia y la fila PHAST.
- omega/omega/consecuencias/resultados.py: COLUMNAS/_CAMPOS con `modelo`, 12.5–37.5 kW/m², 3–10 psi, `tlv_15min`, `tlv_8h`.
- omega/omega/expediente/modelo.py: campos equivalentes en EscenarioRiesgo y ResultadoConsecuencia (no leído; por confirmar).

### Veredicto Anexo 2
**H3-3: PARCIAL -> PEDIR CAMBIOS**. Confianza alta (guía abierta, pp. 39-40 y 42-43 vistas). Límite: no se ejecutó el código ni se leyó modelo.py.
