# Auditoría externa de entrega · PLAN_22DIC.md (versión 1)

**Veredicto: RECHAZADO en su versión 1 · se aprueba con condiciones si antes del 11-dic se cumplen las 6 condiciones de §2.** Confianza del veredicto: **alta (≈80 %)**.

→ **Por qué:** a 13 días naturales (9 hábiles) de la meta, **no existe una sola línea de código en el repo**, **no hay caso piloto**, **no hay guías oficiales descargadas** (`base_leyes/` y `05_legal/` vacías) y la premisa de ALOHA **no tiene fuente**. El plan promete "MIA completa", "motor de consecuencias validado en 2 días" y "cero rechazos", y **ninguna de las tres cosas es verificable ni alcanzable el 22-dic tal como está escrita**.
→ **Lo que sí está bien:** la arquitectura (expediente único → motores → validador → HITL → exportador), la regla "lo numérico es determinista, el LLM solo redacta con cita" y el Plan B para software comercial. **El esqueleto es correcto; el alcance y la medición no.**

Fecha: 2026-12-09 · Auditor externo de entrega · Fuentes revisadas: `PLAN_22DIC.md`, `avance.json`, `00_repos/evaluacion.md`, `01_fundamentos/fundamentos.md`, `02_cursos/cursos_e_instructivos.md`, `03_pipelines/pipeline_{ARSH,MIA,SASISOPA}.md`, `04_insumos/insumos.md`, `CLAUDE.md`, historial git.

---

## 1. Hallazgos por severidad

### P0 · Impiden la fecha

**P0-1 · El plan reconstruye desde cero lo que O.M.E.G.A. ya tiene, y deja la integración para después del 22-dic.**
→ **Evidencia:** el plan dice "Código existente de O.M.E.G.A. vive en la PC de Sebastian… integración después del 22-dic" (§3 y §7). Los pipelines marcan como **TIENE** en O.M.E.G.A. actual: matriz HAZOP xlsx, corridas ALOHA, isopletas, cruce con vulnerabilidad + KML, matriz de Leopold, programa de mitigación y el paquete SASISOPA de +50 documentos docxtpl (`pipeline_ARSH.md` §7, `pipeline_MIA.md` §7, `pipeline_SASISOPA.md` §7). En el repo hoy solo hay archivos .md (`git log`: 5 commits, cero código).
→ **Consecuencia:** se gastan 12 días en rehacer 10 módulos y el 22-dic Sebastian recibe algo que hace menos que lo que ya usa.
→ **Acción:** **Sebastian sube hoy o mañana (10-dic) el código actual de O.M.E.G.A.** (sin datos de cliente) a una carpeta del repo. El orquestador hace un inventario "qué sirve / qué se reemplaza" antes de escribir módulos nuevos. **Regla: reutilizar primero, reescribir solo lo que falla una compuerta.**

**P0-2 · H3 "motor de consecuencias validado" en 2 días está subestimado varias veces y la premisa no tiene fuente.**
→ **Evidencia:** H3 meta 14-dic, con 6 familias de modelos (fuga, gaussiana, Britter-McQuaid, charco, dardo, BLEVE, VCE TNO + TNT) y validación ±20 % contra TNO/CCPS. La investigación propia dice: "La herramienta **no está prescrita** por la guía, POR CONFIRMAR" y "PHAST… el más usado en expedientes de la ASEA" (`fundamentos.md` §2). La evaluación de repos recomienda "radios con **corridas reales de ALOHA** documentadas… **No** usar sustitutos" (`evaluacion.md` §Recomendación 7). Causas de información adicional ya documentadas: "**Modelado no reproducible**" y "radios con criterios no reconocidos" (`pipeline_ARSH.md` §6).
→ **Consecuencia:** un modelo casero sin validación independiente es justo lo que la ASEA puede observar. Un motor de 7 fenómenos validado y documentado son semanas, no 2 días.
→ **Acción:** (1) **Confirmar la premisa ALOHA con documento** (oficio, prevención u observación de la ASEA) a más tardar el 11-dic; si no hay documento, se trata como **riesgo, no como hecho**. (2) **Invertir Plan A y Plan B para el 22-dic:** el radio que va al expediente sale de un software reconocido (PHAST/EFFECTS por un especialista con licencia, o ALOHA si la premisa resulta falsa), capturado como HITL; el motor propio entra como **verificación cruzada y pre-cálculo**, no como fuente oficial. (3) Reducir H3 a **los 2–3 fenómenos del caso piloto**, validados contra los radios aprobados de ese piloto.

**P0-3 · El caso piloto llega tarde: lo necesitan H2 (12-dic) y H3 (14-dic), pero el plan lo pide para el 15-dic.**
→ **Evidencia:** §7 "Sebastian aporta un proyecto anterior a más tardar el 15-dic"; §2 valida "contra los radios de proyectos anteriores de Sebastian"; H2 necesita archivos reales para probar la ingesta.
→ **Acción:** **piloto en `entregas/` a más tardar el 10-dic a las 20:00.** Debe incluir: insumos originales, documento ingresado, **oficio de prevención o información adicional si lo hubo** y resolución. Sin piloto el 11-dic, **H2–H9 se congelan** y el auditor rebaja la meta del 22-dic a "demo con datos sintéticos".

**P0-4 · La base normativa no existe: el validador "cero rechazos" se construiría sobre fragmentos de buscador.**
→ **Evidencia:** `base_leyes/` y `05_legal/` vacías. Los cuatro reportes de investigación dicen que **no abrieron ningún PDF oficial**; los índices de la Guía ARSH 2020, la Guía MIA-P "014" y el número de formato FF-ASEA vigente están **POR CONFIRMAR**. El plan afirma "Sitios oficiales ya habilitados" (§7). Prueba de hoy: `gob.mx/asea` y el PDF de la Guía ARSH 2020 **responden 200**; `dof.gob.mx` **no responde**. O sea: se puede descargar desde gob.mx, pero **nadie lo ha hecho**.
→ **Consecuencia:** una lista de control sacada de memoria o de consultoras no puede prometer cero rechazos.
→ **Acción:** el 10-dic descargar a `base_leyes/` las guías ARSH 2020, MIA-P 014, MIA-R, Estudio de Riesgo (ASEA-00-015-B/C), DACG SASISOPA industrial y de expendio, DACG PRE, Manual de Riesgo Ambiental 2023, ficha ASEA-00-032 y formatos FF-ASEA-061/044. Lo que venga del DOF lo descarga Sebastian a mano. **Cada regla del validador debe citar archivo + página.**

**P0-5 · "MIA completa" automatizada en 2 días no es posible: la MIA depende de trabajo de campo y de capas oficiales.**
→ **Evidencia:** `pipeline_MIA.md` §1.3 y G4: línea base con muestreo de flora y fauna con esfuerzo y fechas, NOM-059, delimitación del sistema ambiental, vinculación POET/PDU/ANP "artículo por artículo". H6 tiene meta 19-dic y comparte fecha con H7.
→ **Acción:** redefinir H6 como **"ensamblador MIA"**: genera capítulos I–VIII, matrices Leopold/Conesa y programa de mitigación **a partir de insumos que el consultor entrega**; la línea base de campo y la vinculación jurídica son **HITL** y entrada, no producto automatizado. Así lo verificable el 22-dic es honesto.

**P0-6 · "Cero errores y cero rechazos" no se puede verificar el 22-dic.**
→ **Evidencia:** la ASEA tarda 60 días hábiles en una MIA y hasta 90 en SASISOPA industrial (`fundamentos.md`, `pipeline_SASISOPA.md`). Nada que ingrese después del 22-dic tendrá respuesta antes de marzo de 2027.
→ **Acción:** cambiar la definición de terminado por una **comprobable el 22-dic**: (a) el paquete del piloto pasa el 100 % de las compuertas con cita a la guía; (b) **reproduce el expediente aprobado del piloto** (mismos capítulos, datos coincidentes, radios dentro de tolerancia); (c) **habría detectado cada causa de prevención** que ese piloto recibió en la vida real; (d) cero `{{ }}`, "XXXX" o "POR CONFIRMAR" en los documentos de salida. "Cero rechazos" queda como **meta de negocio**, medida en el primer ingreso real.

### P1 · Graves, pero no tumban la fecha si se corrigen esta semana

**P1-1 · Faltan entregables que la ASEA exige.**
→ **Programa para la Prevención de Accidentes (PPA):** la ficha ASEA-00-032 exige que el ERA "**ingrese junto con el PPA**" (`cursos_e_instructivos.md` G4 y §F12); el insumo dice "ERA + PPA obligatorios" (`insumos.md`). **El plan no lo menciona.**
→ **Separar ERA y ARSH:** el plan los trata como un solo "ARSH/ERA"; `pipeline_ARSH.md` dice que son dos documentos con guías y destinos distintos (ERA → MIA 015-C o trámite 00-032; ARSH → SASISOPA y PRE).
→ **Protocolo de Respuesta a Emergencias (PRE)**, que usa el ARSH como insumo (`fundamentos.md` §2).
→ **Expediente administrativo:** formato de solicitud vigente (FF-ASEA-061 tras DOF 27-05-2025 y 05-11-2025; FF-ASEA-044 SASISOPA, ambos POR CONFIRMAR), **resumen ejecutivo** de la MIA, protesta de decir verdad, poderes, comprobante de pago con cuota 2026.
→ **SASISOPA:** **documento puente** (requisito DACG → documento → página) y **programa de implementación**; y elegir **régimen industrial o de expendio** antes de generar.
→ **Acción:** añadir a §1 una **lista cerrada de entregables por trámite** (homoclave → archivos de salida) y limitar el 22-dic a **los trámites del piloto**.

**P1-2 · Umbrales del plan no coinciden con la investigación.**
→ **Evidencia:** el plan pone radiación 1.4/5/**12.5** kW/m², sobrepresión 0.5/1/**3** psi y toxicidad **AEGL/ERPG**. La investigación da zona de alto riesgo **5 kW/m², 1 psi, IDLH** y amortiguamiento **1.4 kW/m², 0.5 psi, TLV**; 12.5 kW/m² y 3 psi son **daño a equipo / efecto dominó** (`pipeline_ARSH.md` R6, [F19]).
→ **Acción:** configurar umbrales **bloqueados** como en G-R6, separar "zonas ASEA" de "efecto dominó" y dejar AEGL/ERPG solo como dato adicional hasta confirmar en la guía 2020.

**P1-3 · Pesos que inflan el avance.**
→ **Evidencia:** la prueba de punta a punta (H9) pesa **5 %** y la app (H8) 10 %: se puede reportar **85 % sin que nada funcione de punta a punta**. `avance.json` reporta **H1 = 40 %** con `base_leyes/` vacía y ningún PDF oficial leído; nada de la base está "auditado".
→ **Acción:** H1 baja a **15 %** real hoy (investigación hecha, auditoría y fuentes primarias pendientes). Ver regla de medición en §4.

**P1-4 · Dependencias de Sebastian sin fecha de corte ni consecuencia.**
→ El §8 pide piloto, fuente ALOHA y formato corporativo, pero sin hora límite ni plan si no llegan. Falta además: **código actual de O.M.E.G.A.**, **quién firma los HITL 2 y 3** (ingeniero de proceso y especialista en riesgo) y si hay **licencia PHAST/EFFECTS** disponible.
→ **Acción:** cada petición con **fecha y hora de corte** y "qué pasa si no llega" (ver §3).

**P1-5 · "Se abre con doble clic" en la PC de Sebastian no está planeado.**
→ El repo se construye en Linux; la PC de Sebastian es otra máquina (Nuitka y login viven allá). geopandas/shapely/fastkml en Windows suelen fallar al empaquetar.
→ **Acción:** H8 incluye **prueba de instalación en la PC de Sebastian el 19-dic**, no el 21.

### P2 · Mejoras

→ **P2-1 · Datos de cliente hacia el LLM (Gemini):** el plan no dice qué datos salen de la máquina. Añadir regla: solo prosa sin datos personales, o consentimiento del cliente.
→ **P2-2 · Calendario real:** 12-dic (día no laborable de facto en muchas oficinas), dos fines de semana dentro del plan y cierre de año; la disponibilidad de los revisores humanos se cae después del 19-dic.
→ **P2-3 · Cambios normativos en curso:** NOM-023-ASEA-2026 (DOF 25-11-2026) cancela la NOM-005-ASEA-2016 y puede mover el Acuerdo de Informe Preventivo de 2017; delegación de facultades abrogada el 20-10-2026 cambia quién firma. Registrar como reglas con fecha de vigencia.
→ **P2-4 · Un solo orquestador** coordina 10 constructores y 4 investigaciones; el plan no reserva tiempo para revisar el trabajo de los subagentes ("cada módulo lo audita alguien distinto" sin fecha).
→ **P2-5 · MIA-R e Informe Preventivo:** fuera de alcance del 22-dic; decirlo explícitamente.

---

## 2. Condiciones para pasar a APROBADO CON CONDICIONES

1. **Código actual de O.M.E.G.A.** en el repo e inventario reutilizable → **10-dic**.
2. **Caso piloto** completo (con su prevención, si la hubo) en `entregas/` → **10-dic 20:00**.
3. **Guías y DACG oficiales** en `base_leyes/` con índice → **11-dic**.
4. **Decisión ALOHA** con documento, o estrategia "software reconocido + motor propio como verificación" → **11-dic**.
5. **Definición de terminado** reescrita con los 4 criterios comprobables de P0-6 y lista cerrada de entregables por homoclave (P1-1).
6. **`avance.json` recalculado** con la regla de §4 (H1 a 15 %).

---

## 3. Plan corregido de hitos (propuesta)

| Hito | Peso | Meta | Criterio de aceptación (verificable) |
|---|---|---|---|
| H0 Insumos de Sebastian: código actual, piloto, decisión ALOHA, alcance | 5 % | 10-dic | Archivos en repo/`entregas/`; alcance = trámites del piloto |
| H1 Base normativa con PDF oficiales e índices de guías | 10 % | 11-dic | Cada guía en `base_leyes/` con índice extraído; 0 reglas sin cita |
| H2 Expediente maestro + ingesta (reutilizando lo existente) | 10 % | 13-dic | Ingesta del piloto llena ≥ 90 % de campos; faltantes listados |
| H3 Consecuencias: fenómenos del piloto + captura de software reconocido | 10 % | 16-dic | Radios del piloto dentro de tolerancia citada; memoria de cálculo generada |
| H4 ARSH y ERA separados + **PPA** | 15 % | 17-dic | Índice 1:1 con guía ARSH 2020 y guía ER; compuertas G-R0…G-R11 pasan |
| H5 SASISOPA (paquete existente) + documento puente + programa de implementación | 10 % | 17-dic | Régimen correcto; cero placeholders; cada uno de los 18 elementos con documento |
| H6 Ensamblador MIA (caps. I–VIII, Leopold/Conesa, mitigación, resumen ejecutivo) | 10 % | 19-dic | Reproduce la estructura del MIA aprobado del piloto; G0–G9 pasan |
| H7 Validador cero rechazos (crece desde H2, no al final) | 10 % | continuo, cierre 19-dic | Detecta el 100 % de las causas de prevención reales del piloto |
| H8 App local instalada en la PC de Sebastian | 5 % | 19-dic | Sebastian la abre sin ayuda y genera un .zip |
| H9 Punta a punta con piloto + HITL + auditoría independiente | 15 % | 21-dic | Los 4 criterios de P0-6 pasan; acta firmada por Sebastian |
| Colchón | — | 22-dic | — |

→ **Fuera del 22-dic (declarado):** MIA regional, Informe Preventivo, los fenómenos que el piloto no usa, integración de login y Nuitka si no son necesarios para abrir la app.

---

## 4. Cómo medir el avance sin inflarlo

→ **Regla 50/100:** un hito vale **0 %** sin código o documento; **máximo 50 %** mientras no pase su criterio de aceptación con el piloto; **100 %** solo cuando un revisor distinto de quien lo hizo registra el PASA con evidencia (archivo + prueba + fecha).
→ **El % lo calcula un script** a partir de pruebas que pasan, no lo escribe a mano el orquestador.
→ **Indicadores aparte del %:** número de "POR CONFIRMAR" abiertos que bloquean salida; compuertas en PASA/total; campos del expediente llenos por ingesta vs. a mano.
→ **Semáforo de dependencias de Sebastian** en `avance.json` (pedido, fecha de corte, recibido sí/no).

---

## 5. HITL: revisión de los puntos de revisión humana

→ **Bien puestos:** 1 (datos del expediente), 2 (HAZOP), 3 (radios y memoria), 5 (firmas, pago e ingreso).
→ **Faltan:**
- **HITL 0 · Decisión de trámite:** modalidad, régimen SASISOPA y homoclave (un error aquí es desechamiento seguro).
- **HITL MIA · Línea base de campo y vinculación jurídica** (POET/PDU/ANP, NOM-059): las firma el consultor ambiental.
- **HITL SASISOPA · Firma de la política por la alta dirección** (`pipeline_SASISOPA.md` S6).
- **HITL ALOHA · Aceptación de la metodología de consecuencias** por el responsable técnico que firma la protesta: él responde por los radios.
→ **Mal dimensionado:** HITL 4 "revisión técnica final de cada documento" con +50 documentos SASISOPA es un cuello de botella; el validador debe entregar al revisor **solo lo que cambió respecto a la plantilla aprobada** más un reporte de compuertas.
→ **Falta nombre y disponibilidad** de cada revisor humano entre el 15 y el 21-dic.

---

## 6. Preguntas de avance (las haré en cada revisión)

1. **¿Cuántas compuertas pasan hoy con el caso piloto, de cuántas en total, y cuál es el enlace a la prueba que lo demuestra?**
2. **¿Cuántos "POR CONFIRMAR" que bloquean la salida siguen abiertos, y cuántas reglas del validador citan archivo + página de una guía descargada?**
3. **¿Qué % de los campos del expediente del piloto llenó la ingesta sola, sin captura manual?**
4. **¿Cuál es la diferencia porcentual entre los radios de O.M.E.G.A. y los radios aprobados del piloto, por escenario y por umbral?**
5. **De las causas de prevención reales del piloto, ¿cuántas detecta hoy el validador?**
6. **¿Qué entregó Sebastian de lo pedido (código, piloto, fuente ALOHA, formato) y qué está vencido?**
7. **¿Cuántos documentos de salida contienen placeholders, "XXXX" o datos de otro cliente?** (meta: cero).
8. **¿Qué hito subió de % desde la revisión anterior, quién lo verificó y con qué evidencia?**

**Siguiente paso de 2 minutos:** Sebastian copia a `entregas/` la carpeta de un ARSH o MIA ya aprobado, con su oficio de prevención si lo tuvo.

---

## Versión para escuchar

Mi veredicto es rechazado en su versión actual, con una ruta clara para aprobarlo con condiciones antes del once de diciembre. La arquitectura es buena: un expediente único, motores de cálculo, un validador, revisión humana y exportación. El problema es el alcance y la forma de medir.

Seis problemas impiden la fecha. Primero, el plan reconstruye desde cero lo que Omega ya hace en la computadora de Sebastian, como el análisis de peligros, las corridas de ALOHA, los mapas y los más de cincuenta documentos del sistema de administración, y deja la integración para después del veintidós. Hay que subir ese código mañana y reutilizarlo. Segundo, el motor propio que sustituye a ALOHA tiene dos días para siete tipos de fenómenos y su validación, y la premisa de que la Agencia ya no acepta ALOHA no tiene documento. Propongo que el radio oficial salga de un programa reconocido, capturado por un especialista, y que el motor propio sirva como verificación. Tercero, el caso piloto llega el quince, pero se necesita desde el diez. Cuarto, la carpeta de leyes está vacía y nadie ha descargado las guías oficiales, aunque el sitio del gobierno ya responde. Quinto, la manifestación de impacto ambiental depende de trabajo de campo, así que en esta fecha solo puede ser un ensamblador de capítulos. Sexto, cero rechazos no se puede comprobar el veintidós, porque la Agencia tarda meses en resolver; la meta comprobable es que el paquete reproduzca un expediente aprobado y detecte las prevenciones reales que ese expediente recibió.

También faltan entregables: el Programa para la Prevención de Accidentes, que debe ingresar junto con el estudio de riesgo; separar el estudio de riesgo ambiental del análisis de riesgo del sector; el documento puente y el programa de implementación del sistema de administración; y el formato de solicitud vigente. Los umbrales del plan mezclan las zonas de la Agencia con los de daño a equipo.

Sobre el avance, el primer hito dice cuarenta por ciento y realmente está cerca de quince. Propongo que ningún hito pase de la mitad sin superar su prueba con el piloto, y que la prueba completa pese quince por ciento y no cinco.

En cada revisión preguntaré cuántas compuertas pasan, cuántos pendientes sin confirmar quedan, cuánto llena la ingesta sola, qué tan cerca están los radios del piloto, cuántas prevenciones reales detecta el validador, qué entregó Sebastian y quién verificó cada avance.
