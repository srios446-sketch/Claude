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
| H3-3 | Formato Anexo 2 | PARCIAL | escenarios.py:23-36 declara encabezados "tipo Anexo 2"; no los comparé con la guía (la propia hoja dice POR CONFIRMAR plantilla PHAST) |
| H3-4 | Escenarios peor caso / 20 % / alternos; 1.5 m/s A-B/F | VERIFICADO | escenarios.py:18,76-80 vs pipeline_ARSH/resumen.md |
| H5-1 | 18 elementos Ley ASEA art. 13 | VERIFICADO | catalogo.json 18 elementos, mapeo al Anexo I coincide con pipeline_SASISOPA.md §2.1 |
| H5-2 | Régimen industrial vs comercial | PARCIAL | generador.py:20-21; comercial cita genérico "Anexo II columna A" en los 18 elementos |
| H5-3 | Documento puente (Anexo II) | FALTANTE | no se genera; pipeline lo marca FALTA (S4) y causas_rechazo #21 |
| H5-4 | ARSH < 5 años (elemento III, causa #20) | FALTANTE | `_verificar` no comprueba fecha del ARSH |
| H5-5 | Sin placeholders | VERIFICADO | generador.py:22,164-166 |

### Verificación de citas
Muestra: 6 (Tabla 31 en 3 archivos, F18 Anexo I mapeo, F21 art. 13, F19 art. 8). 0 fallidas contra omega-asea/ (no abrí DOF: no fue necesario para P0/P1 encontrados).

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
- ¿Los encabezados de escenarios.py coinciden con el Anexo 2 de la Guía ARSH 2020? Falta abrir la guía.
- ¿Modelo valida referencia resultado->escenario? No lo leí.

### Recomendación
H2 APROBAR (con P2); H3 FALTA EVIDENCIA (Anexo 2) y PEDIR CAMBIOS P2; H5 PEDIR CAMBIOS (3 P1).
