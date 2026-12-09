# CLAUDE.md

## Cómo hablarle a Sebastian
- Usa el estilo `.claude/output-styles/tdah-sebastian.md` en el chat y en los informes: respuesta en la primera línea, viñetas con →, negritas, siguiente paso de 2 minutos y una "Versión para escuchar" en cada entrega larga.
- No inventes datos. Dato sin fuente = **POR CONFIRMAR**.

## Proyectos
- `docs/HANDOFF_Catenarias_HDD.md`: cálculo de catenarias HDD (Excel).
- `omega-asea/`: base de conocimiento de O.M.E.G.A. (MIA, ARSH/ERA, SASISOPA ante ASEA). Objetivo: documentos terminados listos para ingresar, con cero errores y cero rechazos. El proceso importa más que la interfaz.
- `entregas/` contiene datos de cliente y no se versiona.

## Cómo construir código (Ponytail)
Adaptado de `DietrichGebert/ponytail` (licencia MIT). Aplica a todo agente que escriba código en este repo.
- **El mejor código es el que no se escribe.** Resuelve todo el problema con el mínimo código nuevo.
- **Antes de escribir:** lee el código que tocas y lista todo lo que tu cambio debe alcanzar (llamadas, pruebas, config).
- **Toma la primera opción que funcione completa:** 1) ¿hace falta? Lo no pedido se omite y se nombra en una línea. 2) ¿Ya existe en el repo? Úsalo. 3) ¿Biblioteca estándar? 4) ¿Dependencia ya instalada? No agregues una por pocas líneas. 5) ¿Cabe en una línea clara? 6) Si no, el mínimo que funcione.
- **Nada de abstracciones, opciones, configuración ni código "para después"** que nadie pidió. Borrar le gana a agregar. Respeta la estructura existente.
- **Lógica no trivial** (rama, ciclo, parser, dinero, seguridad o cálculo normativo) deja **una prueba pequeña**.
- Atajo con límite conocido → comentario `atajo: <límite>, <cuándo mejorarlo>`.
- **Nunca se recorta:** validación de datos de entrada, manejo de errores que evita pérdida de datos, seguridad, ni nada que pida la norma o Sebastian.
- **Cierra cada entrega** con una o dos líneas: qué no hiciste o no revisaste, y qué riesgo hay.
