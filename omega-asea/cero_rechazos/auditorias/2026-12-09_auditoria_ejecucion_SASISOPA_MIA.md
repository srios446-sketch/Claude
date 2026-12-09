## Auditoría de ejecución · SASISOPA y MIA (9-dic-2026)

**Método:** ejecuté el código, no lo modifiqué. Datos sintéticos de `omega/tests` (`test_sasisopa._exp`, `test_mia._exp`). Trabajé en `/tmp/claude-0/s/521579700712/scratchpad/aud_exec/` con copias. Las DACG se leyeron del PDF oficial de ASEA (texto extraído con pdfplumber). Corrí los 25 tests de `test_sasisopa`, `test_mia` y `test_validador_instrumentos`: pasan. El árbol de trabajo tenía cambios sin commit de otra sesión (tramite.py, reglas_verificadas.py); audité ese estado.

### Veredictos
| Instrumento | Veredicto | Razón |
|---|---|---|
| SASISOPA | **INCOMPLETO** | Los 5 P1 previos están cerrados y se comprobaron en ejecución. La compuerta aún deja pasar contenido vacío o de relleno (3 P1 nuevos). |
| MIA | **FALLA** | La compuerta no detecta secciones vacías, matriz de Leopold vacía ni resumen vacío. Deja pasar etiquetas internas [F#] (4 P1). |

### A) SASISOPA
**Cierre de los 5 P1 (ejecutado)**
| P1 | Estado | Evidencia |
|---|---|---|
| HITL 4 bloquea | CERRADO | `omega validar` sobre el paquete recién generado: NO_EXPORTAR, T05 (P0) por `[HITL 4]` y `[a revisar]`. |
| Puente por numeral con Tomo/Sección/Página | CERRADO (con reservas P1-B) | Comercial: 80 filas. Industrial: 117 filas. Ambos regímenes, 7 columnas. Industrial omite el numeral X.6, que está "Derogado" en la DACG (correcto). |
| Programa de Implementación | CERRADO (con reservas P2) | `PI-00_*.docx` en ambos paquetes. Sin él, S02 FALLA (v13). |
| Régimen vs tipo | CERRADO | Industrial con `estacion_servicio` y comercial con `ducto` lanzan `DatosFaltantes` con fundamento. |
| Compuerta S01-S03 | CERRADO | Los tres existen. S03 FALLA sin dictamen (v14). S01 FALLA con una celda vacía (v8). |

**Trámite "completo".** Copias con 208 reemplazos en comercial y 572 en industrial. En `tramite.json`: homoclave 01-005 / 00-021, régimen, pago, firmas de `representante_legal` y `responsable_tecnico`, dictamen, `arsh.fecha`.
→ Antes (HITL sin llenar, sin pago ni firmas): **NO_EXPORTAR** con S03, R02, R13, T05, T06 y T07.
→ Después: **EXPORTAR** en comercial y en industrial. Confirmado: solo con el trámite completo.

**Pruebas adversariales sobre la copia completa (EXPORTAR = la compuerta lo dejó pasar)**
| # | Mutación | Resultado |
|---|---|---|
| v1 | Sección "Desarrollo técnico" vacía | EXPORTAR |
| v2-v6 | Texto "TBD", "Por definir", "Lorem ipsum", "N/A", "..." | EXPORTAR |
| v7 | Puente con "p. N/A" en todas las filas | EXPORTAR |
| v8 | Una celda de ubicación vacía | NO_EXPORTAR (S01) |
| v8b | Ubicación "Tomo 1 / Sección 99 / p. 9999" y documento inexistente | EXPORTAR |
| v9 | PI-00 sin fechas ni evidencia | EXPORTAR |
| v10-v11 | Encabezado con otra razón social u otro proyecto | EXPORTAR |
| v12 | El `.zip` del paquete conserva 23 .docx con "HITL 4" | EXPORTAR |
| v13-v14, v16-v17 | Sin PI-00, sin dictamen, ARSH de 2020, falta firma del RT | NO_EXPORTAR (correcto) |
| v15 | Paquete comercial con trámite industrial_registro | NO_EXPORTAR, solo porque S01 cuenta 80 ≠ 117 filas (detección incidental) |

**Hallazgos**
- → **[P1-A]** Cualquier texto o ninguno en las secciones llenadas pasa (v1-v6). T05 solo busca los marcadores literales. **Corrección:** en `omega/omega/validador/reglas_instrumentos.py` agregar `S04`: en cada `E*.docx` y `M-00`, la sección "4. Desarrollo técnico" debe tener ≥ 40 palabras y no estar en una lista de relleno (TBD, lorem, N/A, por definir, "...").
- → **[P1-B]** S01 solo verifica que la celda no esté vacía (`reglas_instrumentos.py:219`). Pasan "p. N/A", páginas inexistentes y documentos que no están en la carpeta (v7, v8b). **Corrección:** exigir `re.search(r"p\.\s*\d+", f[-1])` y que `f[5]` (Archivo) exista en la carpeta.
- → **[P1-C]** `documentos.py` ignora `.zip` (`EXTENSIONES`). El `Paquete_SASISOPA_*.zip` generado trae 23 .docx esqueleto y se exporta como válido (v12). **Corrección:** agregar `.zip` en `documentos.py`, leer los .docx/.xlsx internos con la misma lógica, o excluir el .zip hasta que se regenere.
- → **[P2]** `documentos._docx` no lee `header.tables`, donde van promovente, RFC y proyecto (v10-v11). T01 y T05 no los ven. **Corrección:** `for t in s.header.tables: ...`, como ya hace `_texto_docx`.
- → **[P2]** S02 solo exige que el archivo exista (v9). **Corrección:** parsear la tabla de PI-00 y exigir fecha de término ≤ ingreso + 2 años (art. 17 fr. II).
- → **[P2]** En la hoja "Documento puente" comercial, VIII.1 y VIII.2 salen con el requisito vacío. `anexos_dacg.json` trae `texto: ''` para esos numerales. **Corrección:** copiar el texto de com. Anexo II, ap. VIII, p. 26 ("Un Mecanismo para el control de los documentos…" y "…de los Registros…").
- → **[P2]** La Matriz de ingreso lleva la columna interna "Estado de revisión" ("Pendiente HITL 4"). **Corrección:** moverla a `_interno/`.
- → **[P2]** Con paquete industrial y tipo `estacion_servicio`, la compuerta no revisa la coherencia régimen-tipo (solo `generar`). **Corrección:** repetirla en S01.
- → **[P3]** Los textos dicen "estacion servicio", sin guion bajo ni acento, en vez del tipo legible.

**Limpieza de marcadores y rutas.** Escaneé los dos paquetes llenos con `[F#]`, `omega-asea`, `O.M.E.G.A`, rutas, `None`, `FALTA EN EXPEDIENTE`, `POR CONFIRMAR` y `TODO`: **0 coincidencias**. Los P2 de la reauditoría (ruta interna, [F#]) están cerrados.

**3 documentos al azar contra la DACG** (semilla fija; PDF 552807 y 1059216, que abrí)
| Documento | Cita del documento | DACG | Resultado |
|---|---|---|---|
| E08-1 (comercial) | Anexo II, ap. X, págs. 27-29 | com. págs. 27-28; título coincide; puente con el numeral 1 | CITA OK. El documento solo trae la paráfrasis "Procedimientos, permisos de trabajo, administración del cambio". El texto del numeral va solo en el puente. |
| E10-1 (comercial) | Anexo II, ap. VIII, p. 26 | com. p. 26: "VIII. Control de documentos y registros", numerales 1 y 2 | CITA OK. Pero el puente deja el requisito vacío (hallazgo P2). |
| E12-1 (industrial) | Anexo I, ap. XIII, págs. 22-23 | ind. págs. 22-23: XIII Preparación y respuesta a emergencias, 9 numerales. Puente con 9 filas | OK. |

### B) MIA
**Generación.** `omega mia generar` produjo el .docx (80 subapartados, 68 con caja HITL), Leopold, resumen, SHP, KML, PRJ y Reporte_HITL.
**`omega validar --instrumento MIA` (sin completar):** NO_EXPORTAR, correcto: M02, M06, R01, R16, T06, T07 y T09.
**Con trámite y todo llenado en una copia** (cajas HITL con texto, resumen limpio, Leopold llena, versión pública, pago, firmas): **EXPORTAR**.

**Lo que está bien (ejecutado)**
- → SHP: EPSG:6372. El .prj en WKT1_ESRI resuelve a 6372 con `CRS.to_epsg`. El primer vértice (2894947.43, 782476.95) coincide con la transformada de pyproj. El anillo es horario.
- → KML: orden lon,lat, anillo cerrado, WGS84. Con datum UTM NAD27 el vértice sale en (-98.24025876, 18.99277494), idéntico a EPSG:26714→4326.
- → Cuartillas = ceil(caracteres/1800). Cuenta tablas, y detectó 31 cuartillas dentro de una tabla (e2) y 22 en párrafo (e3).
- → Estructura contra `estructura.json` (Guía 014): 80/80 en orden (M01).
- → Datos del expediente bien colocados: nombre, RFC, representante, responsable técnico y cédula, superficies (2000, 1450, 72.50 %), coordenadas UTM, geográficas y Lambert. Leopold: 4 actividades × 10 factores, coherentes con TQ-01 y Gasolina.

**Pruebas adversariales (sobre la copia completa)**
| # | Mutación | Resultado |
|---|---|---|
| a | Se borran todas las cajas HITL (secciones vacías) | EXPORTAR |
| b | Cajas con "TBD / por definir / lorem" | EXPORTAR |
| c | Leopold con todas las celdas vacías | EXPORTAR |
| d | Resumen que aún lista las 68 secciones pendientes | EXPORTAR |
| e1 | Resumen casi vacío | EXPORTAR |
| f | .prj en WGS84 | NO_EXPORTAR (M04, correcto) |
| f2 | SHP con grados pero .prj 6372 | EXPORTAR |
| h | Versión pública de 0 bytes | EXPORTAR |
| i | KML con otra ubicación | EXPORTAR |
| j | Lambert X alterada en el .docx | EXPORTAR |
| k-l | Promovente o RFC distinto en el .docx | EXPORTAR |

**Hallazgos**
- → **[P1]** Secciones vacías o de relleno. M02 solo cuenta cajas que empiezan con "SECCIÓN HITL" (`reglas_instrumentos.py:69`). Si se borra la caja o se escribe "TBD", la sección queda vacía y nada lo detecta. M01 solo verifica el encabezado. **Corrección:** agregar `M07`: entre cada Heading 2 y el siguiente debe haber ≥ 40 palabras o una tabla de datos, y ninguna caja con "SECCIÓN HITL".
- → **[P1]** Leopold vacía pasa. M05 solo verifica que el archivo exista (`reglas_instrumentos.py:93-95`). La hoja "Instrucciones" dice "gate G5: matriz sin celdas vacías antes de ingresar", y el gate no existe. **Corrección:** abrir Magnitud e Importancia y exigir todas las celdas C5:L(n) con número no vacío.
- → **[P1]** Resumen. M03 solo cuenta cuartillas, y 0 cuartillas pasa (`mia/generador.py`, `cuartillas`). Pasa un resumen que dice "Secciones pendientes de la MIA… (HITL)" con 68 viñetas. **Corrección:** M03 falla si hay <1 cuartilla o si aparece "HITL", "por designar" o "Secciones pendientes".
- → **[P1]** Etiquetas internas en documentos de ingreso. El .docx MIA tiene 91 etiquetas `[F#]` ("Fundamento: … [F2]; Guía 014 MIA-P ASEA [F4]"), la portada "Borrador ensamblado por O.M.E.G.A.; las secciones marcadas HITL están pendientes", "[HITL]" en el índice y "Estado: pendiente". La hoja Instrucciones del Leopold cita "pipeline_MIA gate G5" y [F4]. T05 pasa 4 documentos "sin marcadores". **Corrección:** en `marcadores.py` agregar `\[F\d+\]`, `\bHITL\b`, `Borrador ensamblado`, `por designar`, `Estado:\s*pendiente`, `pipeline_`. En `mia/generador.py`, quitar las etiquetas [F#] del texto exportado.
- → **[P2]** Cartografía no contrastada. M04 solo mira el .prj. Pasa un SHP con grados (f2) o un KML en otro lugar (i). T02 no compara las coordenadas Lambert del documento (j). **Corrección:** en `_cartografia` comparar el bbox del SHP con `vertices_lambert(exp)` (≤ 1 m) y el KML con `vertices_geo(exp)`. Que T02 compare las columnas Lambert.
- → **[P2]** `exportar.vertices_geo` ignora `poligono_geo.datum` (`exportar.py:21`). Con NAD27 la KML y el Lambert no se mueven (~100 m de error; confirmado). **Corrección:** transformar con `p.datum` antes de exportar.
- → **[P2]** T01 solo compara el nombre del proyecto. Promovente o RFC distintos pasan (k, l). **Corrección:** extender T01 a `proyecto.promovente` y `rfc`.
- → **[P2]** M06 exige que el nombre contenga "publica". Un archivo de 0 bytes pasa (h). **Corrección:** exigir tamaño > 0.
- → **[P3]** I.1.2 "Naturaleza" muestra "Tipo instalacion: estacion servicio". Las etiquetas salen "Rfc" y "Cedula".
- → **[P3]** T09 exige `ubicacion.poligono_geo` aunque `generar` exporta bien desde UTM. `mia generar` reporta 1 faltante y genera de todos modos. Conviene aceptar `poligono_utm`.

### Qué no cubrí
- No generé ni validé la versión pública testada real. Verifiqué solo que el archivo existe y que su nombre contiene "publica".
- No contrasté el texto de los capítulos de la MIA con la Guía 014 más allá de `estructura.json`, ya auditada como PASA.
- Los cuatro P1 de MIA y los tres de SASISOPA se pueden cerrar con reglas pequeñas, cada una con una prueba corta.
