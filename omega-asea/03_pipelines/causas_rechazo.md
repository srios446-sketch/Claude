# Causas de rechazo consolidadas · MIA, ERA/ARSH y SASISOPA (ASEA)

> Subagente C · corte 9-dic-2026. Los fundamentos [F#] y sus URL están en la tabla de fuentes de cada pipeline_*.md; FUND = 01_fundamentos/fundamentos.md.
> **Lectura rápida**: hay 4 desenlaces malos → **prevención** (falta un requisito formal), **información adicional u observaciones** (falta fondo), **desechamiento o caducidad** (no respondiste a tiempo) y **negativa** (fondo insalvable o falsedad).

## TL;DR
- **La mayoría de los rechazos se evitan con 3 controles automáticos**:
  - **Checklist formal** de requisitos;
  - **consistencia transversal** (mismo nombre, coordenadas y sustancias en todos los documentos);
  - **calendario de plazos** para responder.
- **Las negativas de fondo** vienen de 3 fuentes:
  - **ordenamiento territorial** (POET, PDU, ANP);
  - **especies en riesgo**;
  - **falsedad o inconsistencia**. En el SASISOPA, un sistema "no acorde con la normativa y las mejores prácticas".

## Tabla consolidada

| # | Causa | Documento | Efecto | Fundamento | Cómo prevenirla (gate O.M.E.G.A.) |
|---|---|---|---|---|---|
| 1 | Falta un requisito formal: poder, identificación, RFC, formato, pago o responsiva | MIA, ERA, SASISOPA | **Prevención** → si no se subsana, **desechamiento** | LFPA art. 17-A; DACG ind. arts. 9, 18; DACG exp. art. 9 | Checklist de expediente que bloquea la exportación si falta algo |
| 2 | Plazo de prevención vencido sin subsanar (≥ 5 días hábiles LFPA; 10–15 días hábiles DACG) | Todos | **Desechamiento** | LFPA art. 17-A; DACG ind. art. 18; DACG exp. art. 9 | Contador de días hábiles desde la notificación |
| 3 | Homoclave o modalidad equivocada (particular vs. regional; con o sin riesgo) | MIA / ERA | Prevención o información adicional; mala integración | REIA arts. 11, 17; páginas ASEA 015-A/B/C, 024 | Árbol: REIA art. 11 + inventario vs. **Segundo Listado (DOF 04-05-1992)** |
| 4 | Falta el **Estudio de Riesgo** cuando hay actividad altamente riesgosa | MIA | Expediente incompleto | LGEEPA art. 30; REIA arts. 17-18 | Si hay sustancia sobre la cantidad de reporte → ERA obligatorio |
| 5 | Pago con la cuota de otro año o con un nivel de la Tabla A/B mal calculado | MIA | Prevención | LFD art. 194-H | Calculadora Tabla A + Tabla B con cuotas del año del ingreso |
| 6 | Nombre del proyecto distinto entre solicitud, protesta, capítulos y resumen | MIA | Prevención u observación | Guía MIA-P I.1.1 | Variable única de nombre del proyecto |
| 7 | Responsiva sin firma de quien elabora **y** de quien suscribe | MIA, ERA | Prevención | LGEEPA art. 35 Bis 1; REIA art. 36; Guía MIA-P cap. I | Plantilla con dos firmas obligatorias |
| 8 | Entregables incompletos: falta impreso, 4 memorias, versión pública testada, resumen ≤ 20 cuartillas o SHP/KML en Lambert WGS84 | MIA | Prevención | Guía MIA-P caps. II y VIII | Empaquetador que verifica cada archivo y formato |
| 9 | Insuficiencias que impiden evaluar: SA mal delimitado, línea base sin campo, metodología de impactos sin justificar, medidas genéricas, sin PVA | MIA | **Información adicional** (suspende el plazo ≤ 60 días) | REIA art. 22; Guía MIA-P caps. IV–VI | Gates G4–G6 del pipeline MIA |
| 10 | No entregar la información adicional en 60 días | MIA / ERA | **Caducidad** | REIA art. 22; LFPA art. 60 | Alerta a 30, 45 y 55 días |
| 11 | No publicar el extracto en un periódico cuando se abre la consulta pública | MIA | Suspensión → **caducidad** | REIA art. 41 fr. I; LGEEPA art. 34 | Al notificarse la consulta: tarea de 5 días con el texto del extracto ya generado |
| 12 | Proyecto incompatible con el POET (UGA), el PDU o el decreto de una ANP | MIA / ERA | **Negativa** | LGEEPA art. 35 párr. 2 y fr. III a | Cap. III con capas oficiales; **alerta temprana antes de cotizar** |
| 13 | Afectación a especies de la NOM-059 sin medidas suficientes | MIA | **Negativa** | LGEEPA art. 35 fr. III b | Muestreo de campo + medida específica por especie |
| 14 | Falsedad o inconsistencia en los impactos (datos que no cuadran entre MIA, ERA y planos) | MIA / ERA | **Negativa** + sanción al responsable | LGEEPA art. 35 fr. III c; REIA art. 36 | Motor de consistencia: coordenadas, superficies, sustancias y cantidades |
| 15 | Faltan escenarios del ERA/ARSH (peor caso, más probable al 20 %, alternos) o meteorología no conforme (1.5 m/s A-B/F) | ERA / ARSH | Información adicional u observaciones | Guía ARSH 2020 §5.4.2.2 | Plantilla obligatoria de escenarios por sustancia |
| 16 | Umbrales distintos a la Tabla 31 (IDLH/TLV; 5/1.4 kW/m²; 1/0.5 psi) | ERA / ARSH | Información adicional u observaciones | Guía ARSH Tabla 31 | Umbrales bloqueados en la configuración de ALOHA/PHAST |
| 17 | Simulación no reproducible: sin hojas del simulador, sin bases de frecuencias, sin premisas HAZOP | ERA / ARSH | Observaciones | Guía ARSH §5.4.1.3, 5.4.2.1, 5.4.2.2 | Anexo automático de entradas y salidas y bibliografía |
| 18 | Planos de radios sin firmas, fuera de escala (1:50,000–1:500) o sin receptores con nombre | ERA / ARSH / MIA | Observaciones | Guía ARSH §5.5; Guía MIA-P VIII.1.2 | Cajetín con 3 firmas y validación de escala |
| 19 | Escenario en región **A (no tolerable)** sin medidas ni reposicionamiento | ERA / ARSH | Negativa (MIA o SASISOPA) | Guía ARSH §5.4.1.4, 5.7; DACG ind. art. 21 | Bloqueo: no se exporta con riesgo A residual |
| 20 | ARSH vencido (> 5 años), genérico o sin equipo multidisciplinario | SASISOPA | Negativa | DACG ind. Anexo I, II.3–II.4, arts. 12, 21 | Fecha y alcance del ARSH validados contra la instalación |
| 21 | Falta el documento puente, el dictamen del Tercero Autorizado o el Programa de Implementación (≤ 2 años, firmado) | SASISOPA | Prevención → desechamiento | DACG ind. arts. 8, 17; DACG exp. art. 8 | Checklist por régimen |
| 22 | Sistema "no acorde con la normativa aplicable y las mejores prácticas": plantillas genéricas, placeholders o datos de otro cliente | SASISOPA | **Negativa** del registro o de la autorización | DACG ind. arts. 12 fr. II, 21 fr. II | Variables por instalación + detector de `{{ }}`, "XXXX" y nombres ajenos |
| 23 | No atender las observaciones en 30 días hábiles | SASISOPA | **Negativa** | DACG ind. arts. 20-21; DACG exp. arts. 10, 12 | Matriz de respuesta punto por punto + contador |
| 24 | Permiso (CRE/SENER, ahora CNE) faltante o sin anexos | SASISOPA | Prevención | DACG ind. art. 17 fr. X; DACG exp. art. 8 fr. V; LSH 2025 | Validar el permiso antes de armar el paquete |
| 25 | Cambio de sistema estando en incumplimiento del anterior | SASISOPA | Negativa del registro | DACG ind. art. 12 fr. III | Revisar el historial de cumplimiento del cliente |
| 26 | Pedir un requisito que no está registrado en el Portal Ciudadano Único (argumento **de defensa**, no causa) | Todos | — | LNETB (DOF 16-07-2025) art. 6 fr. II | Contestar la prevención citando que el requisito no está registrado |

## POR CONFIRMAR
- Estadística real de causas de rechazo de la ASEA: no hay criterios publicados. Pedir por **transparencia** las resoluciones de información adicional y las negativas de los últimos 2 años.
- Si la ASEA desecha o previene cuando la homoclave es equivocada (#3).
