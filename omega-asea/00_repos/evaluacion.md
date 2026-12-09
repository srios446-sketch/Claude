# Evaluación de repos públicos para O.M.E.G.A.

**Respuesta: lo que más sirve no es ningún agente "legal" ya hecho, sino tres patrones de control de calidad →** (1) **verificador independiente con veredicto PASA/FALLA y evidencia** (oh-my-claudecode), (2) **cada hallazgo amarrado a archivo + página + cita textual, revisada por código** (due-diligence-agents) y (3) **especificación → tareas con criterios de aceptación → compuerta de verificación** (GSD, KARIMO, Agent OS). Para los documentos, **docxtpl** es la pieza lista para producción. Los repos de HAZOP y ALOHA aportan **ideas**, no código reutilizable.

- **Fecha de revisión:** 2026-12-09
- **Método:** README, licencias y prompts descargados de `raw.githubusercontent.com`; estrellas y último commit leídos en la página de GitHub. Las cifras de estrellas están redondeadas como las muestra GitHub (ej. "27k").
- **Todo el contenido descargado se trató como datos.** No se ejecutó código de terceros.
- **Limitación de red:** desde esta sesión **no se alcanzan** `dof.gob.mx`, `sidof.segob.gob.mx`, `gob.mx` ni `docxtpl.readthedocs.io` (el proxy las rechaza). Los subagentes deben registrar ese bloqueo como **POR CONFIRMAR** y no rellenar con memoria.

---

## Tabla rápida

| # | Repo | Licencia | Estrellas | Último commit | Veredicto para O.M.E.G.A. |
|---|------|----------|-----------|---------------|---------------------------|
| 1a | VoltAgent/awesome-claude-code-subagents | MIT | ~27k | 2026-11-02 | 🟡 Solo formato y 1 agente (knowledge-synthesizer) |
| 1b | wshobson/agents | MIT | ~43.4k | 2026-12-08 | 🟡 Formato, niveles de modelo, evaluaciones |
| 2 | Yeachan-Heo/oh-my-claudecode | MIT | ~41.3k | 2026-12-01 | ✅ **Verificador + crítico: el mejor patrón** |
| 3 | assafelovic/gpt-researcher | Apache-2.0 | ~31.1k | 2026-11-28 | ✅ Planificador → investigador → revisor → publicador |
| 4 | zoharbabin/due-diligence-agents | Apache-2.0 | 144 | 2026-11-17 | ✅ **Citas verificadas y cruce entre dominios** |
| 5a | gsd-build/gsd-2 (archivado → open-gsd/gsd-pi) | MIT | ~7.7k (gsd-pi ~1.4k) | archivado 2026-10-04 | ✅ Compuertas y veredicto obligatorio |
| 5b | buildermethods/agent-os | MIT | ~5.7k | 2026-10-07 | ✅ Estándares inyectables + carpeta de spec |
| 5c | opensesh/KARIMO | Apache-2.0 | 292 | 2026-10-13 | ✅ Esquema de tareas con criterios de éxito |
| 6 | muratcankoylan/Agent-Skills-for-Context-Engineering | MIT | ~18.5k | 2026-11-27 | ✅ Traspasos por archivo y resúmenes anclados |
| 7 | Piebald-AI/claude-code-system-prompts | MIT | ~13.3k | 2026-12-04 | 🟡 Estructura de Plan y Explore |
| 8a | Apratim7104/Agentic-AI-Based-Automation-of-HAZOP-Process | MIT según README; **archivo LICENSE vacío en raw → POR CONFIRMAR** | 1 | 2026-10-04 | 🟡 Ideas (veto de seguridad, umbrales en config) |
| 8b | LukaML/HazopLlm | **Sin licencia** (todos los derechos reservados) | 1 | 2026-02-23 | 🟡 Solo ideas (cobertura de palabras guía) |
| 9a | Melionidas31/aloha-ml-surrogate | MIT | 0 | 2026-06-24 | ⬜ No usar para documentos regulatorios |
| 9b | elapouya/python-docx-template (docxtpl) | LGPL-2.1 | ~2.7k | 2025-07-07 (commit); v0.20.2 en PyPI 2025-11-13 | ✅ **Motor de plantillas Word** |

---

## 1a. VoltAgent/awesome-claude-code-subagents

- **Licencia / madurez:** MIT → ~27k estrellas, 3.1k forks, 535 commits, último 2026-11-02.
- **Agentes revisados:** `research-analyst`, `search-specialist`, `scientific-literature-researcher`, `legal-advisor`, `compliance-auditor`, `technical-writer`, `knowledge-synthesizer`.
- **Frontmatter:** `name`, `description` (entre comillas, empieza con "Use this agent when…"), `tools` (lista mínima por rol, ej. el auditor solo `Read, Grep, Glob`), `model` (`sonnet`/`inherit`).

**Qué sirve**
- → **`knowledge-synthesizer` es el único prompt realmente bueno:** "nunca inventes conteos", **cada patrón cita `ruta:línea`**, un patrón exige **al menos 2 fuentes independientes**, lo de una sola fuente se marca "no confirmado", confianza alta/media/baja definida por número de fuentes.
- → **Herramientas mínimas por rol** (el auditor no escribe).

**Qué NO sirve**
- → La mayoría de los prompts (legal-advisor, compliance-auditor, research-analyst) son **listas genéricas de viñetas** ("Compliance achieved", "Risks mitigated") y **plantillas de reporte con métricas inventadas** ("98% compliance score", "$2.3M in risk reduction"). **Eso induce alucinación: prohibido en O.M.E.G.A.**
- → Enfocados en GDPR/HIPAA/SOC 2; nada de derecho mexicano.

**Cómo aplicarlo** → Copiar la regla de "2 fuentes independientes" y "no reportes cifras que no contaste" al agente de causas de rechazo; copiar `tools` mínimos al auditor.

## 1b. wshobson/agents

- **Licencia / madurez:** MIT → ~43.4k estrellas, 4.6k forks, 664 commits, último 2026-12-08. 93 plugins, 199 agentes, 185 skills.
- **Agentes revisados:** `hr-legal-compliance/legal-advisor`, `documentation-generation/docs-architect`, `reference-builder`, `security-compliance/security-auditor`, `comprehensive-review/code-reviewer`.
- **Frontmatter:** `name`, `description` con **"Use PROACTIVELY for…"** (dispara la delegación automática), `model` por nivel (`opus` para revisión crítica, `sonnet` para redacción, `haiku` para tareas rápidas). **No declara `tools`** → hereda todas.

**Qué sirve**
- → **Niveles de modelo según criticidad:** revisor/auditor en el modelo más fuerte.
- → **Evaluaciones reproducibles** (`plugin-eval`, `scorecards/`): casos fijos, varias corridas, intervalos de confianza. **Esto es lo que O.M.E.G.A. necesita para probar "cero rechazos"** con expedientes reales ya resueltos.
- → `legal-advisor` termina con "**marca las áreas que requieren revisión legal específica**" → equivale a nuestro POR CONFIRMAR.

**Qué NO sirve**
- → Prompts de capacidades ("Masters…", "Elite…"), sin protocolo de evidencia.
- → No limitar `tools` es mala idea para un auditor.

**Cómo aplicarlo** → `asea-auditor` con `model: opus`; armar un banco de pruebas con expedientes ASEA ya resueltos (prevenidos, aprobados, negados) para medir el sistema.

## 2. Yeachan-Heo/oh-my-claudecode (OMC)

- **Licencia / madurez:** MIT → ~41.3k estrellas, 3.7k forks, 6,683 commits, último 2026-12-01. Muy activo.
- **Patrón de equipo:** `team-plan → team-prd → team-exec → team-verify → team-fix (bucle)`. 19 agentes (analyst, planner, critic, executor, verifier, document-specialist, writer…).
- **Formato de prompt:** XML con secciones fijas → `Role` (incluye **de qué NO es responsable**), `Why_This_Matters`, `Success_Criteria`, `Constraints`, `Investigation_Protocol`, `Output_Format`, `Final_Response_Contract`, `Failure_Modes_To_Avoid`, `Examples` (Good/Bad), `Final_Checklist`. Usa `disallowedTools: Write, Edit` en verificador y crítico.

**Qué sirve (lo más valioso de toda la revisión)**
- → **Verifier:** "la verificación es una pasada separada; **nunca autoapruebes** trabajo producido en el mismo contexto". **Rechaza de inmediato** si hay "debería", "probablemente", "parece". Cada criterio de aceptación → **VERIFICADO / PARCIAL / FALTANTE con evidencia**. Veredicto **PASA / FALLA / INCOMPLETO** + confianza + número de bloqueadores.
- → **Critic:** "una aprobación falsa cuesta 10 a 100 veces más que un rechazo falso". **Pre-compromiso** (predice 3 a 5 fallas antes de leer), **pre-mortem** ("asume que falló: 5 a 7 escenarios"), **análisis de lo que FALTA**, severidad CRÍTICO/MAYOR/MENOR, hallazgos dudosos van a "Preguntas abiertas".
- → **Document-specialist:** fuente oficial antes que blogs, **marca información de más de 2 años**, anota **versión y fecha de consulta** junto a cada fuente.
- → **Contrato de respuesta final:** el último mensaje debe traer el entregable completo; prohibido cerrar con "listo".

**Qué NO sirve**
- → Las verificaciones son de software (tests, build, typecheck). Hay que **traducirlas a pruebas documentales**.
- → Toda la infraestructura (tmux, HUD, hooks, `.omc/`) es excesiva para O.M.E.G.A.

**Cómo aplicarlo**
- → `asea-auditor` = verifier + critic: lista de verificación contra la guía/DACG oficial, veredicto PASA/FALLA, pre-mortem "¿por qué la ASEA prevendría esto?".
- → En el motor: cada documento (MIA, ARSH, SASISOPA) pasa **plan → redacción → verificación → corrección (bucle)**, y **quien redacta nunca verifica**.

## 3. assafelovic/gpt-researcher

- **Licencia / madurez:** Apache-2.0 → ~31.1k estrellas, 4.3k forks, ~3,500 commits, último 2026-11-28.
- **Equipo (`multi_agents/`, LangGraph):** Humano → **Chief Editor** (coordina) → Browser (investigación inicial) → **Editor** (planea el índice) → por cada sección en paralelo: **Researcher → Reviewer → Revisor** (bucle) → **Writer** (introducción, conclusión, referencias) → **Publisher** (PDF, DOCX, MD).
- **`task.json`:** `max_sections`, `max_plan_revisions`, `include_human_feedback`, `source: web|local`, **`guidelines`** (lista de reglas "MUST" que el Reviewer verifica).

**Manejo de citas (de `gpt_researcher/prompts.py`)**
- → "**Toda afirmación sustantiva, cifra o cita DEBE llevar cita en el texto** a la fuente de donde salió. **NO cites fuentes que no aparezcan** en la información proporcionada."
- → Lista de referencias al final, **sin duplicados**, con hipervínculo.
- → `curate_sources`: prioriza fuentes con **datos y cifras**, no reescribe el contenido de la fuente.

**Qué sirve**
- → **El índice se planea primero y se investiga por sección en paralelo** → para O.M.E.G.A.: el índice de la guía ASEA es el plan; cada capítulo es una sección.
- → **`guidelines` como lista verificable** → convertir cada requisito de la guía oficial en una regla que el revisor marca cumple/no cumple.
- → Revisor con salida "None = aceptado" y límite de rondas → evita bucles infinitos.
- → `source: local` → investigar sobre la biblioteca legal propia (`omega-asea/base_leyes/`).

**Qué NO sirve**
- → El revisor solo juzga contra las guidelines con un LLM; **no verifica que la cita exista en la fuente**. Insuficiente para cero rechazos.
- → Formato APA y orientación a reportes de opinión.

**Cómo aplicarlo** → Motor O.M.E.G.A. = Editor (índice desde la guía oficial) → Redactores por capítulo → Revisor con `guidelines` = requisitos de admisión → Publisher con docxtpl.

## 4. zoharbabin/due-diligence-agents

- **Licencia / madurez:** Apache-2.0 → 144 estrellas, 34 forks, 287 commits, último 2026-11-17. Pequeño pero **probado en adquisiciones reales** según su README; publicado en PyPI y Docker.
- **Arquitectura:** 9 especialistas en paralelo (Legal, Finanzas, Regulatorio, ESG…) → **Análisis cruzado entre dominios** (reglas simbólicas) → **Juez** adversarial → **Fusión y auditoría (31 revisiones de calidad)** → Síntesis ejecutiva (semáforo Go/No-Go).

**Cómo citan**
- → **Cada hallazgo apunta a archivo, página, sección y cita textual exacta.** Las páginas se marcan en el texto extraído (`--- Page N ---`) para poder citar por página.
- → **Verificación de cita en 4 alcances:** página exacta → página ±1 → documento completo (difuso) → otros archivos.
- → **Compuerta de fidelidad** para hallazgos P0/P1: revisa de forma determinista que **números, plazos y negaciones** de la cita coincidan con la fuente (detecta cifras cambiadas o negaciones invertidas).
- → **Válvula NOT_FOUND:** "si no encuentras la cláusula, escribe una brecha" → nuestro **POR CONFIRMAR**.
- → **Juez** revisa el 100% de P0, 20% de P1, 10% de P2, con encuadre acusatorio.
- → **Auditoría numérica:** cada cifra del reporte se recalcula desde la fuente (`numerical_manifest.json`).
- → Citas deduplicadas por (archivo, página, sección, cita).

**Cómo cruzan hallazgos**
- → Todos los especialistas leen el mismo documento; al fusionar, los hallazgos se **ligan al mismo sujeto** y la síntesis los conecta.
- → **Fronteras de dominio explícitas** ("Comercial: NO hagas cálculos financieros"; "No supongas estándares de seguridad: exige evidencia documental").
- → **Contradicciones** (Legal dice P0, Finanzas P2) → arista CONTRADICE que reaparece en la siguiente corrida.
- → Cada cambio de severidad registra **de qué se recalibró y por qué**.
- → Lección clave del autor: **los 17 fallos de calidad en producción fueron instrucciones "MUST" ignoradas → "Python controla el flujo, los LLM son trabajadores"; la verificación es programática, no en prosa.**
- → **El proceso se detiene ante fallas de calidad** en lugar de entregar algo dudoso.

**Qué NO sirve**
- → El dominio (M&A) y la ponderación de riesgos comerciales. El código es grande para importarlo tal cual.

**Cómo aplicarlo**
- → **Formato de hallazgo O.M.E.G.A.:** `[F#]` → archivo/URL + artículo/página + cita textual + fecha DOF + fecha de consulta.
- → **Severidad O.M.E.G.A.:** P0 = causa de desechamiento/negativa; P1 = causa de prevención; P2 = probable solicitud de información adicional; P3 = mejora.
- → En el motor: script que **verifica que cada cita textual exista en el PDF de la ley** (búsqueda exacta → difusa) y que números y plazos coincidan. **Si falla, el documento no sale.**

## 5. GSD-2 / Agent OS / KARIMO (spec → plan → tareas → verificación)

### 5a. gsd-build/gsd-2 → movido a open-gsd/gsd-pi
- **Licencia / madurez:** MIT → gsd-2 ~7.7k estrellas, 6,829 commits, **archivado el 2026-10-04**; sucesor gsd-pi ~1.4k estrellas, 4,717 commits.
- **Flujo:** proyecto → requisitos → (investigación opcional con 4 exploradores en paralelo) → milestone → slices → tasks → **gate-evaluate** (un subagente por compuerta, en paralelo) → **validate-milestone** (3 revisores: requisitos, integración, aceptación) → **run-uat** → complete-slice → **reassess-roadmap**.
- **Regla clave:** la prueba de aceptación **no cuenta como terminada si el archivo de evaluación no trae `verdict: PASS | FAIL | PARTIAL`**.
- **Pila de contexto:** estático (PROJECT, REQUIREMENTS, DECISIONS) → semiestático (KNOWLEDGE, PREFERENCES, RESEARCH previa) → dinámico (CONTEXT, PLAN activo, resumen de la tarea previa, compuertas por cerrar), **recortado por secciones markdown, nunca a media frase**.
- **No sirve:** el producto es un agente de código completo; no instalarlo.

### 5b. buildermethods/agent-os
- **Licencia / madurez:** MIT → ~5.7k estrellas, 132 commits, último 2026-10-07.
- **Patrón:** `discover-standards` (extraer convenciones) → `index-standards` (`standards/index.yml`) → **`inject-standards`** (inyectar solo los estándares relevantes) → **`shape-spec`** en modo plan, preguntando al usuario con opciones.
- **Carpeta de spec:** `specs/AAAA-MM-DD-HHMM-slug/` con `plan.md`, `shape.md` (decisiones), `standards.md`, `references.md`, `visuals/`. **La Tarea 1 siempre es "guardar la spec"** antes de ejecutar.
- **Aplicación:** convertir cada DACG, guía y NOM en un "estándar" indexado (`omega-asea/base_leyes/index.yml`) y **cargar solo los que aplican al proyecto** (tipo de instalación, etapa, sustancia).

### 5c. opensesh/KARIMO
- **Licencia / madurez:** Apache-2.0 → 292 estrellas, 1,206 commits, último 2026-10-13.
- **Flujo:** RESEARCH → PLAN (entrevista estructurada) → TASKS → **REVIEW** (valida tareas contra la realidad antes de ejecutar) → ORCHESTRATE (olas en paralelo) → INSPECT.
- **`tasks.yaml`:** `id`, `title`, `description`, `depends_on`, `complexity` 1-10 (define el modelo: sonnet 1-4, opus 5-10), `priority` must/should/could, **`success_criteria` (3 a 5 criterios concretos y comprobables)**, `files_affected`, `agent_context`.
- **Hallazgos en dos niveles:** cada trabajador escribe `findings.md` (tipo, severidad info/warning/blocker, tareas afectadas, acción requerida); **solo el coordinador** los consolida y propaga.
- **Pre-execution review:** documento de "estado real vs. supuesto" antes de ejecutar.

**Cómo aplicarlo (los tres juntos)**
- → **Spec del expediente** (`specs/AAAA-MM-DD-cliente-tramite/`): datos del proyecto, trámite, homoclave, estándares aplicables.
- → **Tareas por capítulo** con `criterios_de_aceptacion` tomados literalmente de la guía oficial, cada uno con su `[F#]`.
- → **Compuertas** en paralelo (legal, técnica, formato, insumos) → veredicto obligatorio → corrección.

## 6. muratcankoylan/Agent-Skills-for-Context-Engineering

- **Licencia / madurez:** MIT → ~18.5k estrellas, 222 commits, último 2026-11-27. 20 skills.
- **Skills revisadas:** `multi-agent-patterns`, `context-compression`, `filesystem-context`, `context-degradation`.

**Qué sirve**
- → **"Los subagentes existen para aislar contexto, no para jugar a roles."**
- → **Juego del teléfono:** el supervisor parafrasea a los subagentes y pierde fidelidad (≈50% peor según benchmarks de LangGraph citados en la skill). Solución → **el subagente escribe su resultado completo en archivo y devuelve solo un resumen corto + ruta**.
- → **3 a 5 trabajadores por supervisor como máximo**; más allá, añadir otro nivel.
- → **Resumen anclado iterativo:** secciones fijas (intención, archivos modificados, decisiones, siguientes pasos) que funcionan como lista obligatoria; **solo se resume lo nuevo y se fusiona**, no se regenera todo.
- → **Evaluar la compresión con preguntas de prueba**, no con métricas.
- → **Envenenamiento de contexto:** un dato falso se replica; hay que rastrear procedencia y **reiniciar con contexto verificado**.
- → **Choque de fuentes:** declarar **precedencia** (DOF vigente > guía ASEA > material secundario) en vez de acumular.
- → **Perdido en medio:** lo crítico va **al inicio y al final** del prompt.

**Qué NO sirve** → Ejemplos de código Python genéricos; métricas de benchmarks ajenos.

**Cómo aplicarlo** → Cada subagente ASEA escribe su informe completo en `omega-asea/0X_.../` y devuelve **≤300 palabras + ruta**. Reglas críticas (fuentes primarias, POR CONFIRMAR) al inicio **y** repetidas al final del prompt.

## 7. Piebald-AI/claude-code-system-prompts

- **Licencia / madurez:** MIT → ~13.3k estrellas, 738 commits, último 2026-12-04 (sigue cada versión de Claude Code; revisado v2.1.235).
- **Explore:** "especialista en búsqueda de archivos"; bloque **"=== CRÍTICO: MODO SOLO LECTURA ==="** con prohibiciones explícitas (ni archivos temporales, ni redirecciones); fortalezas; guía de herramientas; **"ajusta la profundidad al nivel que pida quien llama"**; **llamadas en paralelo**; reporte final como mensaje.
- **Plan:** `disallowedTools` (Agent, Edit, Write, ExitPlanMode…), `whenToUse`; proceso **Entender requisitos → Explorar a fondo → Diseñar → Detallar el plan** (dependencias, secuencia, retos); **salida obligatoria al final: "Archivos críticos para la implementación" (3 a 5)**.

**Qué sirve** → Prompt corto y duro; prohibiciones al inicio; sección de cierre obligatoria con formato fijo; nivel de profundidad pedido por quien llama.
**Qué NO sirve** → Todo está orientado a código; las variables de plantilla son internas.
**Cómo aplicarlo** → Cada agente ASEA cierra con una sección fija "**Fuentes críticas**" (las 3 a 5 [F#] que sostienen la respuesta) y acepta un nivel `rápido | estándar | exhaustivo`.

## 8. HAZOP: Apratim7104 y LukaML/HazopLlm

### 8a. Apratim7104/Agentic-AI-Based-Automation-of-HAZOP-Process ("DWSIM HAZOP Bridge")
- **Licencia / madurez:** README dice MIT, pero el archivo `LICENSE` en raw salió **vacío → POR CONFIRMAR**. 1 estrella, 4 commits, último 2026-10-04. **Prototipo.**
- **Flujo de 7 etapas:** diagrama del simulador DWSIM → exportación DEXPI (estándar de P&ID) → **80 desviaciones combinatorias** → simulación → **clasificación por umbrales en `risk_thresholds.json`** (OK / WARNING / CRITICAL / HAZARDOUS / CATASTROPHIC) → gráficos → reporte → **debate multiagente** (Ingeniero de proceso, **Ingeniero de seguridad con veto**, Ingeniero de control, Moderador que emite JSON validado `action, target_tag, new_tag, rationale`).
- **Reutilizable (idea):** umbrales de riesgo **en archivo de configuración**, no en el prompt; **veto de seguridad**; posturas obligatorias APOYO/OPONGO/MODIFICAR con 1 razón basada en datos; salida con esquema validado.
- **No reutilizable:** depende de DWSIM y de simulación de proceso; la cita a IEC 61882 es de insignia, no hay mapeo a la metodología que pide la ASEA.

### 8b. LukaML/HazopLlm
- **Licencia / madurez:** **sin licencia → no copiar código**. 1 estrella, 1 commit (2026-02-23).
- **Flujo de 3 etapas:** L1 desviaciones (función × **11 palabras guía**: no, más, menos, además de, parte de, inverso, otro que, temprano, tarde, antes, después) → L2 causas → L3 efectos + bandera `potentially_dangerous`. Cada etapa: **generar → validar (Pydantic) → revisar → regenerar**; al final, revisión cruzada entre etapas.
- **Validadores reutilizables como idea:** sin duplicados, sin campos vacíos, función pertenece a la lista, **cobertura completa de palabras guía por función**.

**Qué se reutiliza para la matriz HAZOP de O.M.E.G.A.**
- → **Esquema de fila validado:** nodo, parámetro, palabra guía, desviación, causa, consecuencia, salvaguardas existentes, frecuencia, severidad, riesgo, recomendación, responsable, **[F#] del P&ID o dato de proceso**.
- → **Validador de cobertura:** cada nodo × parámetro × palabra guía aplicable debe existir o tener "no aplica" justificado.
- → **Matriz de riesgo y umbrales en configuración**, tomados de la guía ASEA de análisis de riesgo (**POR CONFIRMAR** qué matriz exige la ASEA).
- → **Debate con veto de seguridad** para recomendaciones.
- → **El HAZOP lo firma un equipo humano**; el sistema propone filas, no sustituye la sesión.

## 9. ALOHA surrogate y docxtpl

### 9a. Melionidas31/aloha-ml-surrogate
- **Licencia / madurez:** MIT → 0 estrellas, 1 commit (2026-06-24). **Tesis de licenciatura (Indonesia).**
- **Qué es:** red neuronal entrenada con 1,215 corridas de ALOHA para **un solo escenario**: sobrellenado de tanque con **n-hexano**; predice radios de zona roja, naranja y amarilla (R² ~99.6 a 99.8% en ANN).
- **Por qué NO sirve para documentos ASEA:** un sustituto estadístico **no es un modelo reconocido**; fuera del rango de entrenamiento (otras sustancias, fugas en ducto, BLEVE, chorro de fuego) no vale; **ante la ASEA hay que reportar la corrida del modelo con sus datos de entrada**.
- **Qué sí sirve (idea):** el **diseño factorial completo** de variables (viento, temperatura, estabilidad atmosférica, flujo, duración, espesor del charco) → plantilla de **matriz de escenarios** para correr ALOHA y documentar cada corrida; y la idea de un **filtro rápido** para priorizar qué escenarios correr de verdad.

### 9b. elapouya/python-docx-template (docxtpl)
- **Licencia / madurez:** **LGPL-2.1** (uso como librería sin modificarla → compatible con software privado). ~2.7k estrellas, 465 forks, 464 commits; último commit 2025-07-07; **v0.20.2 en PyPI (2025-11-13)**, Python ≥3.7.
- **Cómo funciona:** se diseña el documento en Word (portada, encabezados, índice, tablas) y se insertan etiquetas Jinja2.
- **Funciones clave para O.M.E.G.A.:**
  - → `{{ variable }}` y bloques `{% if %}` / `{% for %}`.
  - → **`{%tr for fila in filas %}`** → filas de tabla repetidas (**matriz HAZOP, tabla de fuentes, radios de afectación**); también `{%p`, `{%tc`, `{%r`.
  - → **`InlineImage`** → mapas de radios, planos, gráficos.
  - → **`RichText` / `R()`** → formato dinámico y **hipervínculos** a DOF.
  - → **`new_subdoc()`** → insertar capítulos como subdocumentos.
  - → **`get_undeclared_template_variables()`** → **lista las variables de la plantilla que no vienen en los datos** → compuerta automática "no se genera si falta un dato".
  - → `replace_pic` / `replace_media` → cambiar logos o imágenes en encabezado y pie.
  - → `render(context, autoescape=True)` para caracteres especiales (<, >, &).
  - → Uso por línea de comandos con un JSON como contexto → **generación masiva**.
- **Limitaciones:** no se pueden **añadir** imágenes dinámicamente en encabezado/pie (solo reemplazarlas); `RichText` no acepta filtros Jinja2; no usar dos etiquetas `{%p`/`{%tr` en el mismo párrafo/fila.
- **Cómo aplicarlo:** **una plantilla .docx por trámite** (MIA particular, MIA regional, ARSH, SASISOPA) con el índice exacto de la guía oficial; datos en JSON validados por esquema; antes de renderizar, `get_undeclared_template_variables()` y "POR CONFIRMAR" = **bloqueo de emisión**.

---

## Recomendación

**Respuesta: construir O.M.E.G.A. como una cadena con compuertas, donde el código controla el flujo y los agentes solo redactan e investigan.**

1. ✅ **Ya hecho:** 6 subagentes en `.claude/agents/` (fundamentos, cursos, pipeline, insumos, legal, auditor) con citas [F#], POR CONFIRMAR, foco en prevención/rechazo y retorno ≤300 palabras.
2. **Biblioteca legal propia primero** → descargar a mano los PDF del DOF (la red de esta sesión no llega a dof.gob.mx) a `omega-asea/base_leyes/` con un `index.yml` estilo Agent OS: norma, fecha DOF, última reforma, URL, qué trámite la usa.
3. **Spec por expediente** (Agent OS + KARIMO): `specs/AAAA-MM-DD-cliente-tramite/` con datos, estándares aplicables y tareas por capítulo con **criterios de aceptación copiados de la guía oficial**.
4. **Flujo por documento** (gpt-researcher + OMC): Editor (índice oficial) → Redactores por capítulo → **Auditor independiente** (PASA/FALLA) → Corrección → máximo 3 rondas → si sigue en FALLA, escala a Sebastian.
5. **Verificación programática, no en prosa** (due-diligence): script que comprueba que **cada cita textual existe en el PDF fuente** y que números, plazos y negaciones coinciden; si no, **no se emite**.
6. **Generación con docxtpl**: plantilla por trámite; compuerta con `get_undeclared_template_variables()`; ningún "POR CONFIRMAR" en el documento final.
7. **HAZOP y radios**: esquema de fila validado + cobertura de palabras guía; radios con **corridas reales de ALOHA** documentadas por escenario. **No** usar sustitutos de ML en documentos que se ingresan.
8. **Banco de pruebas** (wshobson): 5 a 10 expedientes reales ya resueltos (incluidas prevenciones) para medir si el auditor habría detectado cada causa de prevención.

**Siguiente paso de 2 minutos:** lanza `asea-legal` con la pregunta "¿Qué DACG y guías oficiales vigentes rigen ARSH y SASISOPA y cuál es su última reforma en el DOF?" para llenar `omega-asea/base_leyes/`.

---

## Versión para escuchar

Revisé catorce repositorios públicos para ver qué le sirve a Omega, el sistema que debe producir manifestaciones de impacto ambiental, análisis de riesgo y sistemas de administración de seguridad para la Agencia de Seguridad, Energía y Ambiente sin un solo rechazo.

La conclusión principal es que ningún agente legal ya hecho sirve tal cual. La mayoría son listas genéricas de capacidades y algunos incluso inventan métricas en sus ejemplos, lo cual es justo lo que no queremos. Lo valioso son tres ideas de control de calidad.

La primera viene de un proyecto llamado oh my claude code. Tiene un verificador que nunca revisa su propio trabajo, rechaza cualquier frase como debería o probablemente, y entrega un veredicto claro de pasa o falla, con evidencia para cada criterio. También tiene un crítico que, antes de leer, predice dónde va a fallar el trabajo y hace un ejercicio de imaginar que ya fracasó.

La segunda viene de un proyecto de auditoría para fusiones de empresas. Cada hallazgo se amarra a un archivo, una página y una cita textual, y un programa revisa que esa cita exista y que los números y plazos coincidan. Si no encuentra algo, el agente debe declararlo como brecha en lugar de inventarlo. Su autor aprendió que los modelos ignoran las instrucciones escritas en mayúsculas, así que el control debe hacerlo el código.

La tercera es el flujo de especificación, plan, tareas y verificación, que aparece en tres proyectos. Cada tarea lleva criterios de aceptación comprobables y nada se da por terminado sin un veredicto escrito.

Para las plantillas de Word, la librería python docx template está lista para usarse. Permite repetir filas de tabla, insertar mapas y, muy importante, detectar qué datos faltan antes de generar el documento.

Los proyectos de análisis de peligros y operabilidad son prototipos. Sirven como idea para validar que la matriz cubra todas las palabras guía y para dar veto al ingeniero de seguridad, pero no como código. El modelo que imita a ALOHA solo cubre un escenario de hexano y no debe usarse en documentos que se ingresan.

Ya quedaron listos seis subagentes de investigación con citas numeradas, tabla de fuentes y la marca por confirmar cuando no hay fuente. El siguiente paso es armar la biblioteca legal propia, porque desde esta sesión no se puede entrar al Diario Oficial de la Federación.
