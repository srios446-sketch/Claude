# Plan O.M.E.G.A. · Funcionando el 22 de diciembre de 2026

**En una línea:** el 22-dic O.M.E.G.A. se abre, recibe los archivos del proyecto y entrega los paquetes ARSH/ERA, MIA y SASISOPA listos para revisión humana y firma, con un motor de consecuencias propio en lugar de ALOHA.

Versión 2 · 2026-12-09 · Autor: orquestador (Claude) · Lo audita: auditor externo de entrega.

## Cambios v2 (respuesta a la auditoría externa que rechazó la v1)
→ **P0-1 Código existente:** Sebastian sube hoy el código actual de O.M.E.G.A.; se reutiliza primero (HAZOP, mapas, plantillas) y solo se construye lo que falte. Entra en H2.
→ **P0-2 Radios:** Sebastian tiene **PHAST o EFFECTS**. Los radios que van al expediente salen de ese software (**HITL**). O.M.E.G.A. exporta los escenarios listos para capturar, importa los resultados y su motor propio **solo verifica** (±20 %) los fenómenos del piloto. H3 baja de 15 % a 10 %.
→ **P0-3 Piloto:** llega el **10-dic**, con su oficio de prevención si lo tuvo.
→ **P0-4 Base legal:** ya existe `05_legal/` (94 instrumentos, 38 reglas de admisión y rechazo) y `base_leyes/indice.md` (67 ligas oficiales).
→ **P0-5 MIA:** H6 es un **ensamblador de capítulos con HITL**: O.M.E.G.A. arma lo que sale del expediente y de las capas oficiales; el trabajo de campo y la vinculación jurídica los firma una persona.
→ **P0-6 Cero rechazos:** se mide contra el piloto: el paquete reproduce el expediente aprobado y el validador detecta las prevenciones reales que recibió. H9 sube de 5 % a 15 %.
→ **P1:** se agregan el **PPA** (Programa para la Prevención de Accidentes, ingresa con el ERA) y la separación **ERA / ARSH**; los umbrales de zona son solo los de la Guía ARSH (5 / 1.4 kW/m², 1.0 / 0.5 psi, IDLH / TLV); 12.5 kW/m² y 3 psi quedan solo como daño a equipo. No se cita NOM-007-SECRE-2010 (no vigente).

## 1. Qué significa "funcionando" (definición de terminado)
→ **Se abre:** una aplicación local (navegador en `localhost`) que arranca con un solo comando o doble clic.
→ **Ingresa archivos:** el usuario sube PDF, DOCX, XLSX, imágenes, KML/KMZ/SHP y llena un formulario de datos del proyecto.
→ **Expediente maestro único:** todos los datos (coordenadas, superficies, capacidades, inventarios, sustancias) viven en un solo archivo `expediente.json`; ningún documento toma datos de otro lado. Ataca la causa de rechazo número uno: datos que no coinciden.
→ **Termina los entregables:** genera los .docx, .xlsx, mapas (.png/.html/.kml) y un .zip por instrumento.
→ **Compuertas cero rechazos:** antes de exportar, un validador automático revisa la lista de control de cada documento; si algo falla, no exporta y dice qué falta.
→ **HITL** (*human in the loop*, revisión humana obligatoria) en 5 puntos, ver §4.

## 2. El impedimento: ALOHA
→ **Premisa de Sebastian:** ASEA ya no acepta ALOHA. **POR CONFIRMAR con fuente** (subagente dedicado, §6).
→ **Solución:** motor de consecuencias propio, `omega/consecuencias/`, con modelos públicos y citables:
- **Fuga:** gas por orificio (estrangulado / no estrangulado), líquido por Bernoulli, flasheo de líquidos presurizados.
- **Dispersión:** gaussiana Pasquill-Gifford para gas neutro; Britter-McQuaid para gas denso (gas LP, gas natural frío).
- **Incendio de charco:** Mudan / Shokri-Beyler, con flujo de radiación a distancia.
- **Dardo de fuego:** modelo de llama cónica (API 521 / Chamberlain).
- **BLEVE / bola de fuego:** correlaciones del CCPS y del TNO Yellow Book.
- **Explosión de nube (VCE):** TNO multienergía y equivalente TNT.
- **Umbrales:** radiación de 1.4 / 5 / 12.5 kW/m² y sobrepresión de 0.5 / 1 / 3 psi (criterios de las guías ASEA; confirmar los vigentes); toxicidad AEGL / ERPG.
→ **Validación:** comparar contra casos resueltos del TNO Yellow Book / CCPS y contra los radios de proyectos anteriores de Sebastian. Tolerancia ±20 %, documentada en una memoria de cálculo que viaja con el ARSH.
→ **Plan B:** si ASEA exige un software comercial con nombre (PHAST, EFFECTS), O.M.E.G.A. exporta los escenarios en formato de captura para ese software (HITL) y recibe de vuelta los radios.

## 3. Arquitectura (proceso primero, interfaz después)
```
ingesta → expediente.json → motores → validador cero rechazos → HITL → exportador
```
| Módulo | Qué hace | Tecnología |
|---|---|---|
| `omega/ingesta` | Extrae texto y tablas de PDF/DOCX/XLSX, coordenadas de KML/SHP, y pide lo que falta | pdfplumber, python-docx, openpyxl, fastkml/shapely |
| `omega/expediente` | Esquema único y validado del proyecto | pydantic + JSON |
| `omega/consecuencias` | Sustituto de ALOHA (§2) | numpy, código propio |
| `omega/riesgo` | Nodos y matriz HAZOP, matriz de riesgo, escenarios | reglas + plantillas; borrador LLM opcional |
| `omega/territorio` | Mapas de radios, receptores vulnerables (DENUE/Censo), KML | folium, simplekml, geopandas |
| `omega/mia` | Capítulos, matriz de Leopold/Conesa, programa de mitigación | plantillas + LLM con citas |
| `omega/sasisopa` | Paquete de +50 documentos con datos del cliente | docxtpl |
| `omega/normativo` | Motor Normativo: base de leyes con artículos citables | índice local de `base_leyes/` |
| `omega/validador` | Listas de control cero rechazos ejecutables | reglas en código |
| `omega/app` | Interfaz local: subir archivos, revisar, aprobar, descargar | Streamlit |
→ **Redacción con LLM:** se puede cambiar de proveedor (hoy O.M.E.G.A. usa Gemini). Todo lo numérico es determinista; el LLM solo redacta prosa y cada párrafo normativo lleva cita.
→ **Código existente de O.M.E.G.A.:** vive en la PC de Sebastian. Este repo construye el núcleo nuevo y después se integra lo que sirva (simulador, login, Nuitka).

## 4. Puntos HITL (no se automatizan, a propósito)
1. **Confirmar datos del expediente** (cliente / consultor).
2. **Validar la sesión HAZOP** (ingeniero de proceso).
3. **Revisar los radios y la memoria de cálculo** (especialista en riesgo).
4. **Revisión técnica final** de cada documento.
5. **Firma del responsable técnico y del representante legal**, pago de derechos e ingreso a la plataforma ASEA.
→ **100 % = todo automatizado excepto estos 5 puntos.**

## 5. Hitos y avance (barra de porcentaje)
| Hito | Peso | Meta |
|---|---|---|
| H1 Base de conocimiento auditada | 10 % | 11-dic |
| H2 Integración del código actual + expediente maestro + ingesta | 10 % | 12-dic |
| H3 Puente PHAST/EFFECTS + verificador propio | 10 % | 14-dic |
| H4 Pilar A: ARSH/ERA + PPA completo | 15 % | 16-dic |
| H5 Pilar C: SASISOPA (paquete docxtpl) | 10 % | 17-dic |
| H6 Pilar B: MIA (ensamblador de capítulos + HITL) | 10 % | 19-dic |
| H7 Validador cero rechazos (3 listas) | 10 % | 19-dic |
| H8 App local que abre, recibe y entrega | 10 % | 20-dic |
| H9 Prueba piloto: reproduce el expediente y detecta sus prevenciones | 15 % | 21-dic |
| **Colchón** | — | 22-dic |
→ **El orden** prioriza el pilar que ya se construía (A), luego el de más valor comercial y menor riesgo técnico (C), y al final el más pesado en redacción (B).
→ **Fuente única del avance:** `omega-asea/avance.json`, que alimenta la página de avance.

## 6. Trabajo en paralelo (subagentes)
→ **Ya terminados:** revisión de repos e insumos técnicos. **En curso:** fundamentos, cursos, pipeline y legal.
→ **Nuevo · Sustituto de ALOHA:** confirmar la postura de ASEA sobre ALOHA, qué software y modelos acepta, y los umbrales vigentes.
→ **Nuevo · Auditor externo de entrega:** audita este plan, pide avances y emite veredicto en cada revisión.
→ **Constructores:** un subagente por módulo, con pruebas automáticas. Cada módulo lo audita alguien distinto de quien lo escribió.

## 7. Riesgos
| Riesgo | Impacto | Mitigación |
|---|---|---|
| ASEA exige software comercial con nombre | Alto | Plan B de §2 y confirmación temprana (12-dic) |
| Sin caso piloto real para H9 | Alto | Sebastian aporta un proyecto anterior a más tardar el 15-dic |
| Guías sin texto oficial descargable | Medio | Sitios oficiales ya habilitados; lo restante queda POR CONFIRMAR y bloquea solo ese punto |
| Redacción de la MIA larga y variable | Medio | Plantillas por capítulo y borrador LLM con citas, más el HITL 4 |
| Código actual de O.M.E.G.A. en la PC | Medio | Núcleo nuevo en el repo; integración después del 22-dic |

## 8. Qué necesito de Sebastian
1. **Un proyecto anterior completo** (ARSH o MIA ya ingresado o aprobado), para la prueba piloto, el **10-dic**. Va en `entregas/`, que no se versiona.
0. **El código actual de O.M.E.G.A.**, hoy (confirmado).
2. **La fuente** de que ASEA ya no acepta ALOHA (oficio, prevención o criterio), si la tienes.
3. **Formato corporativo** en Word (logo, encabezados) para las plantillas.
