# ¿ASEA ya no acepta ALOHA? Investigación para el motor de consecuencias de O.M.E.G.A.

**Respuesta corta: la premisa NO se confirma.** Ningún documento público de ASEA o SEMARNAT prohíbe ALOHA ni nombra un software obligatorio. La guía vigente pide **"software especializados y reconocidos … de preferencia con licencia"** [F1][F2]. Eso, más tres requisitos que ALOHA no cubre solo (TNT al 10 %, mezclas y hojas de trabajo completas), explica por qué un consultor puede decir que "ya no pasa".

Versión 1 · 2026-12-09 · Autor: subagente de consecuencias (Claude) · Fuentes en §8.

---

## 1. TL;DR
→ **Premisa "ASEA ya no acepta ALOHA": NO CONFIRMADA.** No hay prohibición escrita en la Guía ARSH, que sigue siendo la de julio de 2020: ASEA la volvió a subir el 18-nov-2025 con el mismo texto [F1][F2][F3]. Tampoco la hay en la guía de Estudio de Riesgo [F4] ni en el manual de evaluación de ASEA de 2023 [F5].
→ **Lo que sí dice la guía:** software "especializado y reconocido", **"de preferencia con licencia"** [F1 §5.4.2.2]. ALOHA es gratuito (NOAA/EPA), así que **no es lo preferido, pero tampoco está prohibido**.
→ **Por qué ALOHA solo se queda corto ante la Guía ARSH** (inferencia propia con [F1][F11][F12]):
- La guía exige sobrepresión con **equivalente TNT y 10 % de la energía** [F1 p. 29]. El módulo de explosión de ALOHA usa otro modelo (Baker-Strehlow-Tang, **POR CONFIRMAR** en [F11]) y no ofrece TNT.
- La guía pide simular **mezclas con su composición** [F1 p. 29]. ALOHA solo modela **sustancias puras y unas cuantas soluciones** [F12].
- Pide **memoria de cálculo** del inventario, de la tasa y del tiempo de descarga, más las **hojas de trabajo del simulador** [F1 p. 29-30].
→ **Material de gobierno sigue usando ALOHA:** una presentación oficial publicada en gob.mx (25-nov-2022) lista ALOHA junto a PHAST y SCRI, y hace un ejemplo con ALOHA [F6].
→ **Hay una sola cosa que sí podría existir:** criterios internos de evaluación. ASEA evalúa con "hojas de evaluación" (UGI-RA-ERA-HE-002, Guía ARSH) que viven en su SharePoint interno y **no son públicas** [F5]. Si la premisa viene de prevenciones reales, ahí estaría. → **POR CONFIRMAR** con un oficio de prevención concreto.
→ **Decisión para O.M.E.G.A.:** un motor propio con modelos públicos y memoria de cálculo trazable **cumple la letra de la guía** si se documenta como "software especializado" validado. El riesgo está en "de preferencia con licencia": hay que mantener el **Plan B** (exportar escenarios para PHAST/EFFECTS) [PLAN §2].

## 2. Postura ASEA (qué exige el modelado)
→ **Escenarios** [F1 §5.4.2.2]:
- **Peor Caso:** el mayor inventario de cada sustancia (el tanque más grande; en tubería, el mayor diámetro × la mayor longitud entre válvulas de seccionamiento).
- **Caso Más Probable:** fuga del **20 % del diámetro equivalente**.
- **Casos Alternos:** los escenarios de la región No Tolerable y los de interés en ALARP, con orificio del **20 % y del 100 %**, y ruptura total si son recipientes.
→ **Software:** "especializados y reconocidos … **de preferencia con licencia**", para radiación, dispersión tóxica, sobrepresión y derrame marino [F1 p. 28]. **No nombra ninguno.**
→ **Datos de entrada que hay que declarar** (incisos a-j) [F1 p. 29]: clima (T, HR, viento, presión), estabilidad, dimensiones, condiciones de operación, propiedades y composición, diámetro de fuga, tasa, **tiempo de fuga** (ligado a los tiempos de aislamiento), inventario liberado, dirección y altura.
→ **Memoria de cálculo obligatoria:** inventario y tasa de descarga, con los criterios de cada dato que se alimenta al simulador [F1 p. 29]. Lo mismo pide la guía ERA [F4 p. 9].
→ **Con ignición y sin ignición por separado:** si la sustancia es tóxica e inflamable, se calculan aparte la nube tóxica y la radiación [F1 p. 29].
→ **Sobrepresión:** **equivalente TNT con 10 % de la energía total** [F1 p. 29][F4 p. 10].
→ **Meteorología:** **1.5 m/s con estabilidad A-B (día) y F (noche)** [F1 p. 29-30]. Se pueden usar otros valores si 10 años de datos los demuestran. Se sugiere usar la condición más crítica. La Tabla 30 de la guía da las clases de Pasquill.
→ **Formato:** Anexo 2, "Datos de especificación de Escenarios de Riesgo", con el campo **"Software de Simulación"** y los modelos (dardo, BLEVE, charco, flamazo, CVCE/UVCE, explosión física, nube tóxica) [F1 Anexo 2]. También se entregan las **hojas de trabajo del simulador** con entradas y resultados [F1 p. 30].
→ **Planos:** escala de 1:50 000 a 1:500, con los receptores nombrados [F1 §5.5].
→ **Personal:** debe tener experiencia en simulación y en el software usado [F1 p. 30].
→ **Software citado en material de gobierno** (no es lista oficial): PHAST, SCRI, ALOHA, TRACE, TSCREEN, DEGADIS, HEGADAS [F6]. El Atlas Nacional de Riesgos también usa SCRI, ALOHA o PHAST [F6]. **EFFECTS (TNO/Gexcon) no aparece en ninguna fuente de ASEA** → **POR CONFIRMAR**.

## 3. Umbrales vigentes (Tabla 31, Guía ARSH 2020) [F1][F2]
| Efecto | Alto riesgo por daño a equipos | **Zona de Alto Riesgo** | **Zona de Amortiguamiento** |
|---|---|---|---|
| Toxicidad | — | **IDLH** (ppm) | **TLV 8 h TWA o TLV 15 min STEL** (ppm) |
| Radiación térmica | 12.5 a 37.5 kW/m² | **5.0 kW/m²** | **1.4 kW/m²** |
| Sobrepresión | 3 a 10 psi | **1.0 psi (0.070 kg/cm²)** | **0.5 psi (0.035 kg/cm²)** |
→ En kPa: 1 psi = **6.895 kPa**, 0.5 psi = **3.447 kPa** (conversión física).
→ La guía ERA (SEMARNAT/ASEA) usa los mismos valores, con TLV8 [F4 p. 10].
→ **AEGL-2/AEGL-1** solo aparecen en la guía del **Atlas Nacional de Riesgos (CENAPRED)**, no en ASEA [F6]. **ERPG no aparece en ninguna fuente de ASEA.** Para ASEA → usar **IDLH/TLV**. Los valores por defecto de ALOHA (AEGL/ERPG/PAC) **no son los de ASEA**.
→ **Referencia EPA** (no obligatoria en México): 1 psi; 5 kW/m² durante 40 s para bola de fuego y charco [F8][F10].

## 4. Modelos: ecuación de referencia y fuente
Notación: Cd = coeficiente de descarga, A = área del orificio, P0/T0 = presión y temperatura aguas arriba, Pa = presión atmosférica, γ = Cp/Cv, M = masa molar, R = 8.314 J/mol·K.

| # | Modelo | Ecuación de referencia (forma estándar) | Fuente citable | Estado |
|---|---|---|---|---|
| M1 | **Gas, flujo estrangulado** | Hay estrangulamiento si P0/Pa ≥ ((γ+1)/2)^(γ/(γ−1)) (≈1.89 para γ=1.4). ṁ = Cd·A·P0·√[(γM/RT0)·(2/(γ+1))^((γ+1)/(γ−1))] | [F17] Crowl & Louvar cap. 4; [F15] TNO cap. 2; [F13] (relación crítica). EPA simplificada: **QR = HA·Pt·(1/√Tt)·GF** (lb/min; in², psia, K) [F8 Ap. D.6] | Forma verificada (física estándar); página del libro **POR CONFIRMAR** |
| M2 | **Gas, flujo no estrangulado** | ṁ = Cd·A·P0·√{(2M/RT0)·(γ/(γ−1))·[(Pa/P0)^(2/γ) − (Pa/P0)^((γ+1)/γ)]} | [F17][F15] | Igual |
| M3 | **Líquido (Bernoulli)** | ṁ = Cd·A·√[2ρ(P−Pa) + 2ρ²g·h]; Cd ≈ 0.61 en orificio de borde agudo | [F17] cap. 4; EPA ec. 7-2 con factor de densidad DF [F8 Ap. D.7.1] | Forma estándar; tabla DF **POR CONFIRMAR** |
| M4 | **Flasheo** | f_v = Cp·(T−Tb)/ΔHv; forma exacta: f_v = 1 − exp[−Cp(T−Tb)/ΔHv]. Con arrastre de aerosol, lluvia de líquido ≈ 2·f_v (regla práctica) | [F17] cap. 4; [F15] cap. 2; EPA factor de flasheo del propano = 0.38 [F8] | Regla de aerosol **POR CONFIRMAR** |
| M5 | **Evaporación de charco** | EPA: QR = 0.284·U^0.78·MW^(2/3)·A·VP/(82.05·T) (lb/min; m/s, ft², mmHg, K) o QR = 1.4·LFA·A. Crowl & Louvar: Qm = M·K·A·Psat/(Rg·TL), con K = 0.83·K0·(M0/M)^(1/3). Líquido en ebullición: balance de calor con el suelo (TNO) | [F8] Ap. D; [F17] cap. 3; [F15] cap. 3 | Coeficientes **POR CONFIRMAR** contra el texto de la EPA |
| M6 | **Dispersión gaussiana (pluma)** | C(x,y,z) = Q/(2π·u·σy·σz)·exp(−y²/2σy²)·[exp(−(z−H)²/2σz²) + exp(−(z+H)²/2σz²)]. Puff: Q*/((2π)^1.5·σx·σy·σz)·… | [F17] cap. 5; [F15] cap. 4; [F11] | Estándar |
| M7 | **Coeficientes de Briggs** (rural, x en m) | A: σy=0.22x(1+0.0001x)^−½, σz=0.20x · B: 0.16x(…)^−½, 0.12x · C: 0.11x(…)^−½, 0.08x(1+0.0002x)^−½ · D: 0.08x(…)^−½, 0.06x(1+0.0015x)^−½ · E: 0.06x(…)^−½, 0.03x(1+0.0003x)^−1 · F: 0.04x(…)^−½, 0.016x(1+0.0003x)^−1. Urbano, clase D: σy=0.16x(1+0.0004x)^−½, σz=0.14x(1+0.0003x)^−½ | Briggs 1973 (ATDL 79), reproducido en [F17] y [F16]; urbano D verificado en [F14] | **Tabla rural POR CONFIRMAR** contra [F17]/[F16] (sale de memoria técnica, no de una fuente abierta) |
| M8 | **Gas denso, Britter-McQuaid** | Se entra a curvas o nomogramas con dos grupos adimensionales: g0'=g(ρ0−ρa)/ρa; continuo: α = ½·log10[g0'²·q0/(u^5)], eje x/(q0/u)^½. Criterio de denso: (g0'·q0/u³)^(1/3) ≥ 0.15 | Britter & McQuaid 1988, HSE CR 17/1988 [F24]; [F16] cap. 2; DEGADIS en ALOHA [F11] | Coeficientes de las curvas **POR CONFIRMAR** (el libro no es de acceso abierto) |
| M9 | **Incendio de charco** | Tasa de quemado de Burgess: m'' = 0.001·ΔHc/(ΔHv + Cp·ΔT) kg/m²s. Altura de Thomas: L/D = 42·[m''/(ρa√(gD))]^0.61. PEE de **Mudan**: E = 140·e^(−0.12D) + 20·(1−e^(−0.12D)) kW/m². **Shokri-Beyler:** E = 58·10^(−0.00823D) kW/m². q = E·F·τ, con factor de visión de un cilindro (Mudan) y τ = 2.02·(Pw·x)^−0.09. EPA: X = PFF·√A [F8 ec. 10-1, Ap. D.11] | [F22] Mudan 1984; Shokri & Beyler 1989 (SFPE); [F15] cap. 6; [F16] cap. 3; [F8] | Formas conocidas; constantes **POR CONFIRMAR** contra el original |
| M10 | **Dardo de fuego** | API 521 (fuente puntual): D = √(τ·F·Q/(4π·K)), donde F = fracción radiada y Q = calor liberado. Chamberlain (1987): llama como cono truncado (longitud, ángulo, anchos y PEE) | [F23] API 521 (de pago); Chamberlain en [F15] cap. 6 | Ecuación API **POR CONFIRMAR** (norma de pago) |
| M11 | **Bola de fuego / BLEVE** | CCPS: D = 5.8·m^(1/3); t = 0.45·m^(1/3) (m < 30 000 kg) o 2.6·m^(1/6) (m > 30 000 kg). TNO: D = 6.48·m^0.325; t = 0.852·m^0.26. q = E·F·τ con PEE ≈ 200-350 kW/m². EPA: modelo de Hymes, Tabla de Referencia 30 [F8] | [F16] cap. 3; [F15] cap. 6; [F8] | Constantes **POR CONFIRMAR** contra el libro |
| M12 | **VCE, equivalente TNT** (**el que exige ASEA**) | W_TNT = η·m·ΔHc/ΔH_TNT, con **η = 0.10** [F1] y ΔH_TNT = 4680 kJ/kg [F8]. Distancia escalada Z = R/W^(1/3) con curvas de Kingery-Bulmash. EPA a 1 psi: **X = 17·(0.1·W·ΔHc/ΔH_TNT)^(1/3)** (m, kg) ≡ **D = 0.008·W^(1/3)** (millas, lb de propano) | [F1] (η 10 %); [F8] Ap. C/D; [F15] cap. 5 | **Verificado numéricamente** (§5 C3) |
| M13 | **VCE, multienergía TNO** | R̄ = R/(E/P0)^(1/3); curvas de fuerza 1-10 (ΔPs/P0 contra R̄) | van den Berg 1985 [F25]; [F15] cap. 5 | Curvas **POR CONFIRMAR** (digitalizarlas del Yellow Book) |
| M14 | **VCE, Baker-Strehlow-Tang** | Velocidad de llama Mf según reactividad, congestión y confinamiento → curvas de sobrepresión | Baker et al. 1996 [F25]; [F16]; usado por ALOHA (**POR CONFIRMAR** en [F11]) | Tabla Mf **POR CONFIRMAR** |

→ **Para cumplir ASEA basta M12 (TNT al 10 %).** M13 y M14 quedan como verificación de sensibilidad.

## 5. Casos de prueba con números (detalle en `casos_prueba.json`)
→ **C1 · EPA, gas (diborano):** HA = 5 in², Pt = 30 psia, T = 298 K, GF = 17 → **QR = 148 lb/min** [F8]. Recalculado: 147.7 ✔.
→ **C2 · EPA, VCE de 10 000 lb de propano (peor caso):** **0.17 mi** a 1 psi [F8]. Recalculado: 0.172 mi = 277 m; con la fórmula TNT, 280 m ✔.
→ **C3 · EPA, VCE de 50 000 lb de propano:** **0.3 mi** (Tabla de Referencia 13) [F8]. Recalculado: 0.295 mi = 474 m ✔.
→ **C4 · Relación crítica de estrangulamiento con γ = 1.4:** 0.528, es decir, P0 ≥ **1.89 atm** [F13] ✔.
→ **C5 · Pasquill (Tabla 30, ASEA):** U < 2 m/s con radiación fuerte → **A**; de noche con nubes ≤ ½ → **F**; U > 6 m/s con radiación fuerte → **C** [F1].
→ **C6 · Conversión de umbrales:** 1 psi = 0.0703 kg/cm² (la guía redondea a 0.070) [F1].
→ **C7 · Charco de benceno con ALOHA (CENAPRED):** 5 kW/m² → **20 m**; 1.4 kW/m² → **32 m** [F6]. **Entradas incompletas** (no da diámetro ni masa) → sirve solo como orden de magnitud.
→ **C8 a C10 · Cálculos propios de autocomprobación** (no son casos publicados): metano estrangulado, bola de fuego CCPS contra TNO, y PEE de Mudan contra Shokri-Beyler. Sirven para pruebas de regresión del código, **no como validación externa**.
→ **Hacen falta casos publicados de charco, dardo y Britter-McQuaid:** los ejemplos de CCPS, TNO y Crowl & Louvar están en libros que no son de acceso abierto → **POR CONFIRMAR** (se necesita el libro físico o el PDF del Yellow Book, que se descarga gratis de publicatiereeksgevaarlijkestoffen.nl, pero este entorno lo bloquea).

## 6. Librerías de Python de código abierto (no se ejecutó nada)
| Librería | Qué trae | Licencia | Madurez | Uso sugerido |
|---|---|---|---|---|
| **pyELDQM** (SIHPCC/pyeldqm) | Gaussiana, gas denso (Britter-McQuaid), charco y dardo, BLEVE | **MIT** | PyPI 0.1.3, "Alpha"; 7 estrellas; último cambio 13-abr-2026 [F18] | **Verificador cruzado**, no núcleo |
| **HyRAM+** (sandialabs/hyram) | Chorros de H₂, metano y propano; dardo; sobrepresión; dispersión | **GPL-3.0** (obliga a liberar el código si se distribuye) | PyPI 7.0, "Production/Stable"; Sandia; 53 estrellas; activo (7-dic-2026) [F19] | Verificador de dardo y sobrepresión; **no se puede incrustar en un producto cerrado** |
| **fluids** (Caleb Bell) | Flujo compresible, orificios, alivio API 520 | MIT | PyPI 1.3.1, "Production/Stable" [F20] | Descarga (M1-M3) |
| **chemicals** (Caleb Bell) | Propiedades; LFL/UFL; TWA/STEL | MIT | 1.5.2, "Production/Stable" [F20] | Base de sustancias |
| **thermo** (Caleb Bell) | Equilibrio de fases y mezclas (flasheo) | MIT | 0.6.1, "Alpha" [F20] | Flasheo de mezclas (M4) |
| **CoolProp** | Propiedades de alta precisión | MIT | 8.1.0, "Production/Stable" [F20] | Propiedades de gas LP y gas natural |
| lyullee/degadisx, slabx | Reimplementaciones de DEGADIS y SLAB | Sin licencia declarada | 0 estrellas, dic-2026 | **No usar** (sin licencia) |
→ **Recomendación:** núcleo propio con numpy + fluids + chemicals + CoolProp (todo MIT). pyELDQM y HyRAM+ solo para comparar resultados.

## 6-bis. Puente O.M.E.G.A. ↔ PHAST / EFFECTS (ajuste de alcance: los radios oficiales salen del software comercial; el motor propio solo verifica)
→ **Datos de entrada por escenario:** son los mismos bloques del **Anexo 2 de ASEA** [F1], así que conviene usar el Anexo 2 como esquema del puente:
- **Material:** sustancia pura o **mezcla con su composición**. En PHAST, las mezclas se definen como objeto propio, "Mixture" [F26].
- **Equipo:** recipiente o línea, presión, temperatura, fase, inventario, y en tubería su diámetro y longitud [F26].
- **Escenario:** fuga por orificio (diámetro: 20 %, 100 % o ruptura), ruptura catastrófica, ruptura de línea o válvula de alivio; altura y dirección de la descarga; duración o tiempo de aislamiento [F26][F1].
- **Meteorología ("Weathers" en PHAST):** viento y estabilidad de Pasquill (1.5 m/s con A-B y con F, según ASEA), temperatura, humedad, rugosidad y tipo de suelo o dique [F26][F1].
- **Parámetros:** niveles de interés (IDLH/TLV, 5/1.4 kW/m², 1/0.5 psi) y el tiempo de promediado [F1][F26].
- Los nombres exactos de los campos de EFFECTS **POR CONFIRMAR** (no hay manual público de entradas) [F28].
→ **PHAST (DNV):**
- **Importa y exporta en Excel** las entradas de Studies, Equipment, Scenarios, Weathers, Parameters y Mixture compositions, con una plantilla que se instala con el programa [F26][F27].
- Las mezclas que ya existen se saltan o se reemplazan según una opción de la hoja [F27].
- Excel solo se necesita para importar y exportar [F29].
- Desde la versión 8.6 exporta escenarios en **JSON**, pero para KFX (CFD) [F30].
- **No encontré esquema XML** → **POR CONFIRMAR**.
→ **EFFECTS (Gexcon):**
- **Exporta resultados en Excel (.xlsx), Word y contornos en shapefile** [F28].
- Genera un informe Word con entradas, resultados y contornos [F31].
- La exportación de resultados era uno por uno, y se anunció una herramienta múltiple para 2024 (**POR CONFIRMAR** si ya salió) [F32].
- **No encontré importación de escenarios por Excel ni API de entradas** → **POR CONFIRMAR** con Gexcon. Lo más probable es captura manual (HITL) a partir de una hoja de O.M.E.G.A.
→ **Diseño sugerido del puente:**
- O.M.E.G.A. genera una **hoja "Anexo 2" por escenario** y, si es PHAST, llena la **plantilla Excel oficial** (pedirla a Sebastian, porque está en su instalación).
- Recibe de vuelta el Excel o el shapefile de resultados.
- El motor propio recalcula y marca diferencias mayores a ±20 % [PLAN §2].

## 7. POR CONFIRMAR
1. **Origen de la premisa:** pedirle al consultor un **oficio de prevención o de información adicional** de ASEA que rechace ALOHA. Sin eso, la premisa no tiene sustento documental.
2. **Hojas de evaluación internas** UGI-RA-ERA-HE-002 (Guía ARSH): ¿revisan el software? No son públicas [F5]. Se podrían pedir por transparencia (PNT).
3. Que el VCE de ALOHA sea BST y no TNT, y los límites de ALOHA (10 km, 1 h): confirmar en [F11] (host bloqueado aquí).
4. Coeficientes exactos de M5, M7 (rural), M8, M9, M10, M11, M13 y M14 contra los originales: CCPS, TNO, Crowl & Louvar, API 521.
5. Casos publicados de charco, dardo, BLEVE y gas denso con entradas completas.
6. Que EFFECTS o un "software propio documentado" se acepten explícitamente: no hay fuente pública. ASEA solo dice "especializado y reconocido".
7. Fecha exacta de la guía ERA de SEMARNAT (ASEA-00-015-B) [F4].
8. Hosts bloqueados en esta sesión: epa.gov, noaa.gov y publicatiereeksgevaarlijkestoffen.nl. Las cifras de la EPA vienen de extractos del buscador, no del PDF.

## 8. Fuentes
| F# | Documento | Emisor | Fecha | URL |
|---|---|---|---|---|
| F1 | Guía para la elaboración del Análisis de Riesgo para el Sector Hidrocarburos (texto leído: §5.4.2.2, Tablas 30-31, Anexo 2) | ASEA | julio de 2020 (rev. 10-08-2020) | https://www.gob.mx/cms/uploads/attachment/file/569599/V.Web_GUIA_ARSH_10.08.2020.pdf |
| F2 | La misma guía, resubida (texto idéntico, diff = 0) | ASEA | PDF del 18-11-2025 | https://www.gob.mx/cms/uploads/attachment/file/1059308/002_GU_A_ARSH.pdf |
| F3 | Página "Guías" de ASEA (enlaza F2 como vigente) | ASEA | consultada 09-12-2026 | https://www.gob.mx/asea/acciones-y-programas/guias-420185 |
| F4 | Guía para la presentación del Estudio de Riesgo, modalidad Análisis de Riesgo | SEMARNAT/ASEA | **POR CONFIRMAR** | https://www.gob.mx/cms/uploads/attachment/file/217544/ASEA-00-015-B_gu_a_estudio_de_riesgo.pdf |
| F5 | Manual de procedimientos para la atención de trámites en materia de Riesgo Ambiental, UGI | ASEA | octubre de 2023 | https://www.gob.mx/cms/uploads/attachment/file/876787/MP_Riesgo_Ambiental__07112023_validado.pdf |
| F6 | "Materiales peligrosos: simulación de escenarios de accidentes" (Tema 4) | Gobierno de México (autor del PDF: Subdirección de Riesgos por Inundación, presumiblemente CENAPRED) | 25-11-2022 | https://www.gob.mx/cms/uploads/attachment/file/788901/TEMA_4_MATERIALES_PELIGROSOS.pdf |
| F7 | Artículo "Actualización de la Guía ARSH" (hoy redirige a la portada de ASEA) | ASEA | 20-08-2020 según buscador (**POR CONFIRMAR**) | https://www.gob.mx/asea/articulos/actualizacion-de-la-guia-para-la-elaboracion-del-analisis-de-riesgo-para-el-sector-hidrocarburos |
| F8 | RMP Guidance for Offsite Consequence Analysis (EPA 550-B-99-009) y apéndices | US EPA | abril de 1999 | https://www.epa.gov/sites/default/files/2013-11/documents/oca-chps.pdf · https://www.epa.gov/sites/default/files/2017-05/documents/oca-apds.pdf |
| F10 | General RMP Guidance, cap. 4 OCA | US EPA | abril de 2004 | https://www.epa.gov/sites/default/files/2013-11/documents/chap-04-final.pdf |
| F11 | ALOHA 5.4.4 Technical Documentation (NOS OR&R 43), de Jones et al. | NOAA | noviembre de 2013 | https://repository.library.noaa.gov/view/noaa/2669 |
| F12 | Limitaciones de ALOHA (sustancias puras, viento constante) | NOAA OR&R | consultada 09-12-2026 | https://response.restoration.noaa.gov/node/204 |
| F13 | Brennen, *Internet Book on Fluid Dynamics*, "Choked flow" | Caltech | s/f | http://brennen.caltech.edu/fluidbook/basicfluiddynamics/compressibleflow/chokedflow.pdf |
| F14 | Fórmulas de Briggs en código R (cita Briggs 1973, ATDL 79) y forma funcional (OSTI) | holstius/plume; OSTI | s/f | https://rdrr.io/github/holstius/plume/src/R/Briggs.R · https://www.osti.gov/biblio/5329140 |
| F15 | *Methods for the calculation of physical effects* ("Yellow Book", CPR 14E), 3.ª ed. | TNO / VROM | 2005 | https://publicatiereeksgevaarlijkestoffen.nl (bloqueado aquí) |
| F16 | *Guidelines for Consequence Analysis of Chemical Releases* | CCPS/AIChE | 1999 | libro (de pago) |
| F17 | Crowl & Louvar, *Chemical Process Safety*, 3.ª ed. | Pearson | 2011 | libro (de pago) |
| F18 | pyELDQM | SIHPCC (GitHub/PyPI) | v0.1.3, 2026 | https://github.com/SIHPCC/pyeldqm · https://pypi.org/project/pyeldqm/ |
| F19 | HyRAM+ | Sandia National Laboratories | v7.0, 2026 | https://github.com/sandialabs/hyram |
| F20 | fluids, chemicals, thermo, CoolProp | C. Bell; CoolProp | 2026 | https://pypi.org/project/fluids/ · https://pypi.org/project/chemicals/ · https://pypi.org/project/thermo/ · https://pypi.org/project/CoolProp/ |
| F21 | Estudio comparativo PHAST contra ALOHA en tanques de tolueno (PHAST da zonas más grandes) | Springer Nature Communities | s/f | https://communities.springernature.com/posts/hazards-of-toluene-storage-tanks-in-a-petrochemical-plant-modeling-effects-consequence-analysis-and-comparison-of-two-modeling-programs |
| F22 | Mudan 1984, *Prog. Energy Combust. Sci.* 10; Shokri & Beyler 1989, *J. Fire Prot. Eng.* | revistas | 1984 y 1989 | artículos (de pago) |
| F23 | API Std 521, *Pressure-relieving and Depressuring Systems* | API | edición vigente **POR CONFIRMAR** | norma (de pago) |
| F24 | Britter & McQuaid, *Workbook on the Dispersion of Dense Gases*, CR 17/1988 | UK HSE | 1988 | informe **POR CONFIRMAR** el acceso |
| F25 | van den Berg 1985 (*J. Haz. Mat.* 12); Baker et al. 1996 (*Process Safety Progress* 15) | revistas | 1985 y 1996 | artículos (de pago) |
| F26 | Phast/Safeti Help: Data tab, Excel input/output | DNV | consultada 09-12-2026 | https://mysoftware.dnv.com/download/public/phast/Help/Safeti/Content/3b_refOther/ovrRibbonData.htm |
| F27 | Phast 7.0 Release Letter & Notes (plantilla Excel) | DNV (vía SIL Japón) | s/f | https://www.sil.co.jp/News/PDF/Phast7.0_ReleaseLetter&Note.pdf |
| F28 | Página de producto de EFFECTS (exportación xlsx, Word, shapefile) | Gexcon | consultada 09-12-2026 | https://www.gexcon.com/software/effects/ |
| F29 | Preguntas frecuentes de Phast y Safeti | DNV | consultada 09-12-2026 | https://www.dnv.com/software/services/plant/phast-safeti-FAQ/ |
| F30 | Notas de versión de Phast 8.6 y Safeti 9.0 (exportación JSON a KFX) | DNV | s/f | https://mysoftware.dnv.com/download/public/phast/release_notes/safeti_09_0_0_release_notes.pdf |
| F31 | Herramienta de exportación de EFFECTS | Gexcon KB | consultada 09-12-2026 | https://knowledge.gexcon.com/docs/export-tool-effects |
| F32 | Preguntas frecuentes de resultados de EFFECTS | Gexcon KB | **POR CONFIRMAR** | https://knowledge.gexcon.com/docs/en/output-effects |
→ Del F8 se usaron **extractos del buscador** (epa.gov está bloqueado aquí). Las cifras C1-C3 se recalcularon y cuadran.

## 9. Versión para escuchar
Sebastian, la respuesta corta es que no se confirma que la ASEA haya dejado de aceptar ALOHA. Revisé la guía oficial para el análisis de riesgo del sector hidrocarburos. Es la de julio de 2020, y la ASEA la volvió a subir en noviembre de 2025 con el mismo texto. La guía no prohíbe ningún programa y tampoco nombra ninguno. Pide software especializado y reconocido, y agrega "de preferencia con licencia". ALOHA es gratuito, así que no es lo preferido, pero no está vetado. Una presentación de gobierno de 2022 todavía lo usa en sus ejemplos.

Lo que sí explica la queja del consultor es que ALOHA, usado solo, no cubre todo lo que pide la guía. La guía exige calcular la explosión con el método del equivalente en TNT, con el diez por ciento de la energía, y ALOHA usa otro método. La guía pide simular mezclas con su composición, y ALOHA trabaja con sustancias puras. Y pide una memoria de cálculo de cuánto se fuga y durante cuánto tiempo, más las hojas de trabajo del programa.

Los umbrales siguen igual. Zona de alto riesgo: IDLH para tóxicos, cinco kilowatts por metro cuadrado y una libra por pulgada cuadrada. Zona de amortiguamiento: TLV, uno punto cuatro kilowatts y media libra. Las condiciones de clima son viento de uno punto cinco metros por segundo, con estabilidad A-B de día y F de noche.

Para el motor propio dejé la ecuación y la fuente de cada modelo, y armé casos de prueba de la EPA que ya cuadran: la fuga de gas da 148 libras por minuto y la explosión de diez mil libras de propano llega a 280 metros. Faltan casos publicados de incendio de charco, dardo de fuego y gas denso, porque esos libros no son de acceso libre.

Siguiente paso de dos minutos: pídele al consultor el oficio de la ASEA donde rechazaron ALOHA. Si no existe, la premisa queda descartada.
