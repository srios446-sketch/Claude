## Reporte de auditoría · Re-auditoría H5 SASISOPA (9-dic-2026)

**Alcance:** `omega/omega/sasisopa/{generador.py, plantillas.py, catalogo.json}`, la compuerta `omega/omega/validador/*` y `omega/tests/test_sasisopa.py`. **Estándar:** DACG industrial (texto vigente, DOF 04-05-2020; PDF ASEA 552807) y DACG comercial (consolidado, mod. DOF 02-08-2018; PDF ASEA 1059216). Abrí los dos PDF y leí como imagen: ind. págs. 4-7, 16-17, 24-27; com. págs. 5-6, 19, 36-37.

**Límite de esta sesión:** no tuve shell (solo lectura, búsqueda y web). **No generé el paquete ni corrí `omega validar`.** Los puntos 3 y 4 se resolvieron con lectura estática de las plantillas. El texto de los .docx sale de cadenas fijas (plantillas.py), así que el contenido está determinado por el código, pero falta la prueba de ejecución.

### Veredicto
**Estado:** FALLA
**Confianza:** media (análisis estático; no se ejecutó)
**Bloqueadores (P0/P1 abiertos):** 5

### Cierre de los 3 P1 anteriores
| P1 anterior | Estado | Evidencia |
|---|---|---|
| "a verificar" en la matriz | **CERRADO** | generador.py:22 incluye "a verificar" en PROHIBIDOS; catalogo.json ya no lo contiene; generador.py:155-157 bloquea el fundamento. Su equivalente sigue sin detectarse (ver hallazgo 1). |
| Documento puente | **ABIERTO (PARCIAL)** | generador.py:193-201 crea la hoja solo en régimen industrial, con **1 fila por documento** y la columna "Requisito Anexo I". El Anexo II oficial (ind. p. 26) es una lista **por numeral** (1.1, 1.2…) con la columna "**Tomo/Sección/Página donde se puede consultar la información**". La DACG comercial exige lo mismo como **Columna B (Documento Puente)** del Anexo II (com. p. 19), y en comercial no se genera. |
| Vigencia del ARSH (< 5 años) | **CERRADO** | generador.py:43-47 (≥ 1826 días → bloquea); R13 en reglas_verificadas.py:303. Fuente: ind. Anexo I II.3.1 (p. 17), "se deberán actualizar cada 5 años", leído. |

### Requisitos de admisión
| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Los 18 elementos del art. 13, cada uno con su documento | VERIFICADO | catalogo.json tiene 18 elementos; test_sasisopa.py:64-68 |
| 2 | Fundamento por elemento (ind. Anexo I; com. Anexo II col. A) | VERIFICADO (muestra de 6/36) | Abrí com. I (p. 19) y XVIII (p. 36), e ind. I (p. 16), II (págs. 16-17), III (p. 17) y XVII/XVIII (p. 24): coinciden |
| 3 | Política: autorizada por la alta dirección, con los compromisos I.1.2-1.4 (ind.) y 1.2-1.5 (com.) | FALTANTE | La sección "Compromisos de la alta dirección" lleva el texto REVISION (plantillas.py:102-103) |
| 4 | Contenido (mecanismos) de cada apartado del Anexo | FALTANTE | "4. Desarrollo técnico" = texto REVISION en los 18 elementos (plantillas.py:128-129); manual §3 igual (plantillas.py:115-116) |
| 5 | Documento puente industrial (art. 8 fr. III; Anexo II) | PARCIAL | Granularidad por apartado y no por numeral; sin Tomo/Sección/Página; remite a documentos sin contenido |
| 6 | Documento puente comercial (Anexo II col. B) | FALTANTE | generador.py:193 `if regimen == "industrial"` |
| 7 | Programa de Implementación (com. art. 8 fr. III; ind. art. 17 fr. II: firmado, máximo 2 años) | FALTANTE | No existe en catalogo.json ni en generador.py; grep sin resultados |
| 8 | ARSH vigente (< 5 años) | VERIFICADO | Ver arriba |
| 9 | Sin marcadores ni texto de relleno | PARCIAL | PROHIBIDOS y marcadores.PATRONES no detectan "Sección a revisar… (HITL 4)" ni "Pendiente HITL 4" |
| 10 | Régimen coherente con el tipo de instalación | FALTANTE | Ninguna validación; el propio test genera "industrial" para `estacion_servicio` (test_sasisopa.py:26,41) |
| 11 | Permiso vigente (com. art. 8 fr. V) | PARCIAL | `_verificar` exige que `vigencia` exista, pero no la compara con la fecha (generador.py:51-53) |
| 12 | Dictamen de Tercero (ind. art. 8 fr. IV; com. art. 8 fr. III) | FALTANTE en la compuerta | Es externo, pero ninguna regla lo exige |

### Verificación de citas
| F# | Ubicación declarada | ¿Existe? | ¿Números, plazos y negaciones coinciden? | Nota |
|---|---|---|---|---|
| F18 | art. 8 fr. III documento puente (Anexo II) | Sí (p. 4) | Sí | — |
| F18 | art. 9: prevención en 10 días, subsanar en 10 días hábiles | Sí (p. 5) | Sí | — |
| F18 | art. 12 fr. I: negativa si no cumple la Conformación | Sí (p. 5) | Sí | — |
| F18 | art. 17 fr. II: Programa de Implementación, firmado, máximo 2 años | Sí (p. 6) | Sí | — |
| F18 | Anexo I, ap. I Política (p. 16) | Sí | Sí | — |
| F18 | Anexo I, ap. II (págs. 16-17), num. 3.1: 5 años | Sí | Sí | — |
| F18 | Anexo I, ap. III (p. 17) | Sí | Sí | — |
| F18 | Anexo I, ap. XVII y XVIII (p. 24) | Sí | Sí | XVIII continúa en la p. 25 |
| F18 | Anexo I, I.1.1 "firmada por la alta dirección" (evidencia del elemento 1) | Parcial | El texto dice "**autorizada**", no "firmada" | P3 |
| F19 | art. 8 fr. II-III y V (p. 5-6) | Sí | Sí | Mod. DOF 02-08-2018 confirmada en el texto |
| F19 | Anexo II, ap. I (p. 19) | Sí | Sí | Trae Columna B = Documento Puente |
| F19 | Anexo II, ap. XVIII (p. 36) | Sí | Termina en la p. 37 (resultado para el Programa de Implementación) | P3 |

Revisé 12 citas: 0 fallidas en número o plazo y 2 imprecisiones P3.

### Hallazgos
- → **[P1]** **Las plantillas de los 18 elementos, la política y el manual salen sin contenido técnico.** Cada uno lleva "Sección a revisar por el responsable (HITL 4): … no se inventan requisitos". La matriz lleva "Pendiente HITL 4". Ni PROHIBIDOS ni la compuerta (T05) lo detectan, así que se exportaría. Ante ASEA esto es prevención: los documentos "no contengan la información o datos solicitados" (ind. art. 9, p. 5; com. art. 9, p. 6). Si no se subsana, es negativa (ind. art. 12 fr. I). Evidencia: plantillas.py:9-10, 103, 116, 129; generador.py:189, 192. **Corrección:** agregar `"HITL 4"` y `"a revisar"` a PROHIBIDOS (generador.py:22) y el patrón `r"HITL\s*\d"` a marcadores.PATRONES. Agregar la regla `S01` en reglas_instrumentos.py, análoga a M02, que falle si algún .docx contiene REVISION. Sacar la columna "Estado de revisión" de la matriz de ingreso o moverla a `_interno/`.
- → **[P1]** **El documento puente no cumple el Anexo II.** Debe ir por numeral, con la columna Tomo/Sección/Página. En comercial no existe (Columna B). Evidencia: generador.py:193-201; ind. p. 26; com. p. 19. **Corrección:** en catalogo.json, agregar por elemento la lista `numerales_anexo` (texto de cada numeral de ind. Anexo II, págs. 26 y siguientes, y de com. Anexo II col. A, págs. 19-37). En generador.py, generar la hoja "Documento puente" en **ambos** regímenes, con una fila por numeral y las columnas `Requisito | Documento | Sección | Página`. Si la sección o la página están vacías, que bloquee.
- → **[P1]** **Falta el Programa de Implementación** (com. art. 8 fr. III; ind. art. 17 fr. II: firmado por el representante legal, máximo 2 años). Evidencia: no hay plantilla ni regla. **Corrección:** agregar el documento `PI-00` (tabla elemento → actividad → fecha ≤ fecha + 2 años → responsable) en catalogo.json y plantillas.py, más una regla `S02` en la compuerta.
- → **[P1] (sube de P2)** **El régimen no se valida contra `tipo_instalacion`.** Un paquete industrial para una estación de servicio cita la DACG equivocada en las 18 filas, y eso lleva a prevención o negativa (ind. art. 12 fr. I; com. art. 8 fr. II). El caso está probado: test_sasisopa.py:26 + :41. **Corrección:** en `generar_paquete` (generador.py:125), si `tipo_instalacion == estacion_servicio` y `regimen != "comercial"` (o si es `ducto` o `almacenamiento` y el régimen es comercial), lanzar `DatosFaltantes`. Si es `gas_lp` o `gas_natural`, exigir el régimen declarado en el trámite (expendio o distribución: comercial usa el Anexo III para distribución). Cambiar el fixture del test a `"comercial"`.
- → **[P1]** **La compuerta SASISOPA no tiene reglas de producto.** No revisa el puente, el Programa de Implementación, el dictamen de Tercero ni el contenido de cada elemento. Evidencia: grep "puente|programa de implementaci|dictamen" en omega/validador = 0. Con el trámite completo (pago, firmas, ARSH y homoclave), el resultado sería EXPORTAR, por inferencia estática sin ejecutar. **Corrección:** agregar S01-S03 en reglas_instrumentos.py con severidad P1.
- → **[P2]** **`fundamento_regimen.comercial` lleva una ruta interna del repositorio** ("ver omega-asea/05_legal/…md") y llega al manual y a la matriz de ingreso. Evidencia: catalogo.json:6; generador.py:154, 189. **Corrección:** borrar el paréntesis.
- → **[P2]** **Los documentos para ASEA usan etiquetas internas** ([F21], [F18], [F19]) y "DACG industrial (F18)" en lugar del nombre oficial y la fecha DOF. Evidencia: generador.py:20-21; catalogo.json. **Corrección:** en REGIMENES y en los fundamentos, poner el título oficial y "DOF 13-05-2016, última reforma 04-05-2020" o "DOF 16-06-2017, mod. 02-08-2018", y quitar los `[F#]` del texto que se exporta.
- → **[P2]** **La evidencia mínima por elemento es una paráfrasis corta y no la lista de numerales.** El elemento 1 cita F18 también en régimen comercial. Evidencia: catalogo.json:18, 44, 73… **Corrección:** se resuelve con `numerales_anexo` por régimen (ver hallazgo 2).
- → **[P2] (se mantiene)** **No se detectan datos de otro cliente desde el generador.** La compuerta depende de `tramite.nombres_ajenos`, que viene vacío por defecto. Además, `documentos._docx` no lee las tablas del encabezado, que es donde van el promovente y el RFC. Evidencia: documentos.py:28-30; plantillas.py:37-39. **Corrección:** leer `s.header.tables` en documentos.py y advertir si `nombres_ajenos` está vacío.
- → **[P2] (se mantiene)** **La vigencia del permiso no se compara con la fecha.** Evidencia: generador.py:51-53. **Corrección:** `if p.vigencia and p.vigencia < fecha: f.append(...)`. No sube a P1 porque los permisos de expendio suelen tener vigencia larga, pero es una línea de código.
- → **[P2] (se mantiene, no afecta SASISOPA)** **`PROPIEDADES` se usa con estado "PORCONFIRMAR"** (verificador.py:24-29). Es de H3 y solo asesora.
- → **[P3]** La evidencia del elemento 1 dice "firmada" y la DACG dice "autorizada". El apartado comercial XVIII ocupa las págs. 36-37, no solo la 36.

### Pre-mortem (escenarios de prevención)
1. ASEA previene porque los 18 documentos no contienen los mecanismos del Anexo: **no cubierto** (hallazgo 1).
2. ASEA previene porque el documento puente no indica Tomo/Sección/Página por numeral, o porque falta en comercial: **no cubierto** (hallazgo 2).
3. ASEA previene por falta del Programa de Implementación o porque el dictamen no lo evalúa: **no cubierto** (hallazgo 3).
4. ASEA niega por tramitar con la DACG equivocada (estación de servicio con la industrial): **no cubierto** (hallazgo 4).
5. ASEA previene porque el ARSH tiene 5 años o más: **cubierto** (generador.py:43-47; R13).

### POR CONFIRMAR pendientes
- En los documentos generados: ninguno literal. Hay texto equivalente ("Sección a revisar… HITL 4", "Pendiente HITL 4") que sí impide el ingreso.
- En la base: art. 37 comercial y art. 29 BIS industrial; Anexo III XIII-XVIII (distribución). Fuente: sasisopa_fundamento_por_elemento.md:53-60.

### Preguntas abiertas
- Falta la prueba de ejecución: correr `generar_paquete` en ambos regímenes y `omega validar --instrumento SASISOPA` con un tramite.json completo, para confirmar que el resultado es EXPORTAR.
- Hay que decidir si REVISION es un diseño intencional ("esqueleto + HITL 4"). Si lo es, el paquete debe declararse "no ingresable" y la compuerta debe bloquearlo.

### Recomendación
PEDIR CAMBIOS: el código genera esqueletos que la compuerta dejaría exportar; faltan el documento puente por numeral (en ambos regímenes), el Programa de Implementación y la validación del régimen.
