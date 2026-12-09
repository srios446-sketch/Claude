## Reporte de auditoría · H1 base de conocimiento O.M.E.G.A.

**Fecha:** 09-12-2026 · **Auditor:** independiente (no produjo ninguno de los archivos auditados)
**Alcance:** `01_fundamentos/fundamentos.md`; `03_pipelines/` (pipeline_MIA, pipeline_ARSH, pipeline_SASISOPA, causas_rechazo); `05_legal/` (matriz_legal, admision_y_rechazo); `base_leyes/indice.md`. Como apoyo: `02_cursos/cursos_e_instructivos.md` y `04_insumos/insumos.md`.
**Estándar:** los instrumentos primarios: LFPA, LGEEPA, REIA, LFD, LANSI, LSH, DACG SASISOPA Industrial (texto vigente 04-05-2020) y Comercial (con mod. 02-08-2018), Acuerdo ASEA DOF 26-11-2020, Acuerdo ASEA DOF 02-11-2026, NOM-023-ASEA-2026 y Guía ARSH 002. Los leí en las copias oficiales de `/tmp/claude-0/s/521579700712/scratchpad/descargas/` (Cámara de Diputados, DOF, gob.mx/asea) y en dof.gob.mx en vivo.
**Uso previsto:** insumo para las reglas del validador "cero rechazos". No es un documento para ingresar, así que sus POR CONFIRMAR no la bloquean por sí mismos. Las reglas que dependen de ellos sí quedan bloqueadas.

### Veredicto
**Estado:** FALLA
**Confianza:** alta
**Bloqueadores (P0/P1 abiertos):** 3 (P1). Para PASA se necesitan 0.

### Pre-compromiso (causas más probables de error en una base así)
1. Plazos que no coinciden con la fuente o con unidad (hábiles o naturales) ambigua → encontrado (H-2, H-4).
2. Tipo de ficta generalizado sin revisar normas especiales → encontrado (H-1).
3. Cuotas de derechos de otro ejercicio → encontrado (H-3).
4. Normas derogadas o canceladas usadas como vigentes → no encontrado. LSH, NOM-007-SECRE, NOM-005 y NOM-023 están bien tratadas.
5. Homoclaves o modalidades mal asignadas → no encontrado. Todas coinciden con el Acuerdo 2020.

### Requisitos de admisión / reglas candidatas al validador
| # | Regla (texto de la base) | Estado | Evidencia |
|---|---|---|---|
| 1 | Homoclaves MIA: 015-A particular sin AAR, 015-C particular con AAR, 015-B regional con AAR, 024 regional sin AAR | VERIFICADO | Acuerdo DOF 26-11-2020 art. 1o (acdo_plazos_2020_11_26.txt l.161-187); página ASEA de trámites de IA (l.351-399) |
| 2 | IP ASEA-00-041; exención 00-038; cambio de titular 00-017 | VERIFICADO | Página ASEA "Trámites en materia de impacto ambiental" |
| 3 | SASISOPA: 00-021, 00-022, 01-005, 01-006, 01-007, 01-008 | VERIFICADO | Manual Ind. 076 l.685-689; Manual Com. 2025 l.130-140; Acuerdo 2020 l.320-358 |
| 4 | ERA en operación ASEA-00-032 y PPA ASEA-00-030 | VERIFICADO | Acuerdo 2020 l.268-276 |
| 5 | MIA (015-A/B/C, 024): 82 días naturales | VERIFICADO | Acuerdo 2020 l.161-187 ("60 días hábiles" → "82 días naturales") |
| 6 | ERA 00-032 y PPA 00-030: 88 días naturales | VERIFICADO | Acuerdo 2020 l.268-276 ("3 meses" → "88 días naturales") |
| 7 | SASISOPA Ind. 00-022: 124 días naturales | VERIFICADO | Acuerdo 2020 l.357-359 |
| 8 | SASISOPA Com. 01-005/007/008: 82 días naturales | VERIFICADO | Acuerdo 2020 l.320-352 |
| 9 | Prevención MIA "10 días hábiles" | FALLIDO | LFPA 17-A párr. 2: "dentro del primer tercio del plazo de respuesta o, **de no requerirse resolución alguna**, dentro de los diez días hábiles". Ver H-2 |
| 10 | Subsanar ≥ 5 días hábiles; si no, desechamiento; prevención tardía impide desechar | VERIFICADO | LFPA 17-A párr. 1 y 3 (LFPA_vig.txt l.354-373) |
| 11 | Ind. Registro: prevención en 10 días, una vez; subsanar 10 días hábiles; resolución 15 días hábiles | VERIFICADO | DACG Ind. arts. 9 y 11 (l.251-266) |
| 12 | Ind. Autorización: prevención ≤ 20 días hábiles, desahogo 15; admisión 20 (10 tras desahogo); resolución 90 días hábiles; observaciones 50 + 30 con suspensión | VERIFICADO | DACG Ind. arts. 18-20 (l.369-388) |
| 13 | Com.: prevención ≤ 10 días hábiles + 10 para subsanar; observaciones 40 + 30; resolución 60 días hábiles | VERIFICADO | DACG Com. arts. 9-11 (l.308-334) |
| 14 | Información adicional MIA: una sola vez, dentro de 40 días de integrado el expediente; suspensión ≤ 60; caducidad LFPA 60 | VERIFICADO (texto) / PARCIAL (unidad) | REIA 22 (l.917-926); LGEEPA 35 BIS párr. 2. La unidad de días no está definida en la base (H-4) |
| 15 | Integración del expediente ≤ 10 días | VERIFICADO | LGEEPA 35 párr. 1; REIA 21 |
| 16 | Prórroga de hasta 60 días, una sola vez, notificada en los 40 días posteriores a la recepción o 10 días después de la información adicional | VERIFICADO | REIA 46 (l.1347-1371); LGEEPA 35 BIS párr. 3 |
| 17 | Negativa MIA: solo las 3 causas de LGEEPA 35 fr. III a), b), c) | VERIFICADO | LGEEPA l.1868-1877; REIA 45 fr. III |
| 18 | Negativa del Registro Ind. (art. 12 fr. I-III); de la Autorización Ind. (art. 21 fr. II); Com. (art. 12: requisitos u observaciones) | VERIFICADO | DACG Ind. l.268-280 y l.390-402; DACG Com. l.335-343 |
| 19 | Silencio = negativa ficta en MIA y SASISOPA | VERIFICADO | LFPA 17 (l.341-348); página ASEA SASISOPA expendio (sasisopa_exp.htm.txt l.316) |
| 20 | "Ninguna norma revisada otorga afirmativa ficta" | FALLIDO | REIA 33 último párr. (l.1117-1121). Ver H-1 |
| 21 | Tabla 31: IDLH / TLV8h o TLV15min; 5.0 / 1.4 kW/m²; 1.0 / 0.5 psi (0.070 / 0.035 kg/cm²); daño a equipos 12.5-37.5 kW/m² y 3-10 psi | VERIFICADO | Guía ARSH 002 l.1909-1921 |
| 22 | Escenarios: peor caso, más probable 20 %, alternos 20 % y 100 %; 1.5 m/s con A-B/F salvo 10 años de datos; TNT 10 % | VERIFICADO | Guía ARSH 002 l.1781-1885 |
| 23 | ARSH cada 5 años con grupo multidisciplinario | VERIFICADO | DACG Ind. Anexo I, II.3.1 y II.4 (l.909-923); NOM-023 num. 8.11.1 (l.5363) |
| 24 | Ley del Sector Hidrocarburos: DOF 18-03-2025, sin reforma; abroga la LH 2014 (Transitorio 2o); art. 164 | VERIFICADO | lsh_ref.html l.303-310; LSH.txt l.3348-3367 y l.3380-3391 |
| 25 | NOM-023-ASEA-2026: DOF 25-11-2026; vigor a los 180 días naturales; cancela la NOM-005 al entrar en vigor | VERIFICADO | nom023.txt l.1 y l.12046-12053. La fecha 24-05-2027 es un **cálculo** coherente, no texto literal |
| 26 | NOM-007-SECRE-2010 no vigente | VERIFICADO | DOF 05-03-2018 (NOM-007-ASEA-2016): "cancelando y sustituyendo a la NOM-007-SECRE-2010", publicada el 08-02-2011. NOM-020-ASEA-2024 Trans. 2o cancela a su vez la NOM-007-ASEA-2016 |
| 27 | Acuerdo DOF 02-11-2026: art. 2o elimina 00-026, 00-028 y 00-029; art. 1o pide número de autorización del ARSH en el aviso de pozo; art. 3o FF-ASEA-061; vigor el día hábil siguiente | VERIFICADO | acdo_simpl_2026_11_02.txt l.106-113, l.266-301 |
| 28 | LFD 194-H: IP $17,975.34; MIA-P $48,338.98 / $96,680.23 / $145,021.50; MIA-R $63,258.58 / $126,514.87 / $189,771.14; modificación $12,952.55; exención $5,941.17 | VERIFICADO (texto LFD) / PARCIAL (como "cuota 2026") | LFD.txt l.9086-9173 (última reforma DOF 13-11-2026). Anexo 19 RMF 2026 no verificable desde la sesión (sat.gob.mx bloqueado). Ver H-3 |
| 29 | Vigencias: LANSI 11-05-2022; LGEEPA 19-01-2026; REIA 31-10-2014; LFPA 14-11-2025; LCNE con declaratoria del 26-12-2025; Reg. LSH 03-10-2025 | VERIFICADO | Encabezados de Cámara de Diputados en cada .txt |
| 30 | Guía MIA-P: 1 impreso por ambos lados + 4 memorias + versión pública testada + resumen ≤ 20 cuartillas; Lambert (FE 2,500,000; 17°30' / 29°30'; 102° W) | VERIFICADO (guía **no normativa**) | 014_GU_A l.16, l.789-798, l.3633-3733 |
| 31 | Primer y Segundo Listado de AAR: DOF 28-03-1990 y 04-05-1992 | VERIFICADO | DOF codigo=4664066 (la matriz lo marca "de memoria, POR CONFIRMAR": actualizar) |
| 32 | DACG Com. tras la mod. 2018: sigue exigiendo el dictamen del Tercero (art. 8 fr. III); arts. 9-11 sin cambio | VERIFICADO | dacg_sasisopa_com.txt l.256-261 y l.746-759 (cierra el POR CONFIRMAR 2 de pipeline_SASISOPA) |
| 33 | Plazo de prevención y tipo de ficta según las fichas CNARTyS | FALTANTE | catalogonacional.gob.mx: "Access Denied" (cat_*.html) |
| 34 | Monto del aprovechamiento SASISOPA | FALTANTE | Sin fuente en la base |

### Verificación de citas (P0/P1 al 100 %, el resto por muestreo)
| F# / cita | Ubicación declarada | ¿Existe? | ¿Números, plazos y negaciones coinciden? | Nota |
|---|---|---|---|---|
| F8/F9 Acuerdo 26-11-2020 | art. 1o, tablas | Sí | Sí: 82 / 88 / 124 / 82 | — |
| F10 Acuerdo 02-11-2026 | arts. 1o-3o, transitorios | Sí | Sí | — |
| F14 NOM-023 | 8.11.1; Transitorios | Sí | Sí ("cada cinco años"; 180 días naturales) | 24-05-2027 = cálculo |
| F3 LFPA 17-A | párr. 1-3 | Sí | **No** en matriz_legal l.38 y 02_cursos l.45/124 (omiten "de no requerirse resolución") | H-2 |
| LFPA 17 | ficta | Sí | Sí para MIA/SASISOPA; **No** para la afirmación general de matriz l.15 | H-1 |
| F1/F5 LGEEPA 30, 31, 34, 35, 35 BIS, 35 BIS 1, 147 | — | Sí | Sí | — |
| F2/F6 REIA 11, 12, 13, 17-22, 33, 36, 40, 41, 45, 46, 49, 51 | — | Sí | Sí | REIA 33 contradice matriz l.15 |
| F9 LFD 194-H | fr. I-VIII, Tablas A y B | Sí | Sí (montos) | Etiqueta "2026" y "RMF Anexo 4" sin verificar (H-3) |
| F18 DACG Ind. 9, 11, 12, 18-21; Anexo I II.3-4 | — | Sí | Sí | — |
| F19 DACG Com. 8, 9-12, 38 | — | Sí | Sí | — |
| F15/F12 Guía ARSH Tabla 31, §5.4.2.2, num. 3 | — | Sí | Sí | Definición ER vs ERA mal aplicada en pipeline_ARSH (H-5) |
| F1 LSH 164, Trans. 2o y 5o | — | Sí | Sí ("La Agencia se rige por lo dispuesto en su propia ley" está en el párr. 3 del art. 164) | — |
| LANSI 7 fr. I, 13 (18 fr.), 24 | — | Sí | Sí | Cierra el POR CONFIRMAR 6 de fundamentos |
| LNETB 6 fr. II y 24 | — | Sí | Sí | — |
| F25 Segundo Listado | DOF 04-05-1992 | Sí | Sí | — |
| F4 Guía MIA-P VIII.1.1, Tabla 5 | — | Sí | Sí | — |

**Total: 16 grupos de cita revisados (más de 60 afirmaciones puntuales). 3 fallidos (LFPA 17-A en matriz y cursos; ficta en matriz; etiqueta "cuota 2026") y 1 mal aplicado (ER/ERA).**

### Hallazgos
- → **[P1] H-1 Contradicción sobre la ficta.** `05_legal/matriz_legal.md:15` dice "ninguna norma revisada otorga afirmativa ficta", y `matriz_legal.md:46` lista el REIA arts. 29-33 como revisado. Pero el **REIA art. 33 último párrafo** dice: "Tratándose de informes preventivos en los que los impactos ... se encuentren totalmente regulados por las normas oficiales mexicanas, transcurrido el plazo ... sin que la Secretaría haga la notificación correspondiente, se entenderá que dichas obras o actividades podrán llevarse a cabo". `fundamentos.md:116-117` lo trata como criterio secundario del TFJA y lo marca POR CONFIRMAR, cuando está en el reglamento. — evidencia: REIA.txt l.1117-1121. — corrección: la regla del validador queda así: MIA, ER/ERA, PPA y SASISOPA → negativa ficta (LFPA 17); IP del art. 31 fr. I (todo regulado por NOM, p. ej. estaciones de servicio) → efecto positivo (REIA 33); IP de fr. II y III → negativa. Corregir matriz l.15 y l.161, y fundamentos l.116-117 y POR CONFIRMAR 7.
- → **[P1] H-2 Plazo de prevención mal enunciado.** `matriz_legal.md:38` ("en el primer tercio del plazo o 10 días hábiles") y `02_cursos/cursos_e_instructivos.md:45,124` ("dentro de 10 días hábiles") omiten la condición. Según LFPA 17-A párr. 2, la prevención va en el **primer tercio del plazo de respuesta**, y los 10 días hábiles aplican solo "de no requerirse resolución alguna", salvo que una disposición general fije otro plazo. En la MIA (82 días naturales) el primer tercio son 28 días (la fracción cuenta como día completo). Una regla de "10 días hábiles" haría creer al cliente que una prevención del día 20 es extemporánea y lo llevaría a no desahogarla, con el **desechamiento** como resultado. — evidencia: LFPA_vig.txt l.361-373. — corrección: regla por homoclave. MIA: primer tercio del plazo aplicable (fijar si se calcula sobre 82 naturales o sobre 60 hábiles; POR CONFIRMAR con la ficha CNARTyS). Com.: 10 días hábiles (DACG Com. 9). Ind. Registro: 10 días (DACG Ind. 9). Ind. Autorización: 20 días hábiles (DACG Ind. 18).
- → **[P1] H-3 Cuota LFD "2026" sin verificar y fuentes contradictorias.** `pipeline_MIA.md:13` dice "Derechos 2026", y su F9 (l.179) dice "cuotas 2026 según RMF Anexo 4". `matriz_legal.md:39` remite al Anexo 19 RMF y `fundamentos.md:118` deja la cuota 2026 POR CONFIRMAR. Los montos coinciden con el texto consolidado de la LFD (DOF 13-11-2026), pero no comprobé que sean las cuotas actualizadas del ejercicio. Además, la reforma del 13-11-2026 puede cambiarlas desde el 01-01-2027. Un pago mal calculado es causa de prevención (causas_rechazo #5). — evidencia: LFD.txt l.9086-9173; sat.gob.mx no resolvió desde la sesión. — corrección: leer el Anexo 19 RMF vigente al día de pago y anotar la fuente y la fecha. El validador debe exigir el comprobante con la cuota del Anexo 19 del año de ingreso, no los montos fijos.
- → **[P2] H-4 Unidad de días sin definir.** En la base, los plazos de LGEEPA y REIA (10, 40 y 60 días), y "prevendrá en un plazo de diez días" (DACG Ind. 9), aparecen como "días" a secas. `02_cursos:46` los trata como hábiles. Según LFPA art. 28 párr. 2, "En los plazos fijados en días no se contarán los inhábiles, salvo disposición en contrario". — corrección: el calendario del validador cuenta en días hábiles (LFPA 28) todo plazo en "días" sin calificativo, y en naturales solo donde la fuente lo diga (Acuerdo 2020, NOM-023).
- → **[P2] H-5 ER vs ERA invertidos en pipeline_ARSH.** `pipeline_ARSH.md:9,49,111` llama "ERA" al estudio que va dentro de la MIA. Según la Guía ARSH (l.152-164, l.277-279), el **ER** (LGEEPA 30) se incorpora a la MIA y solo usa 5.1-5.3, 5.4.1.2-5.4.2, 5.5, 5.6 y 5.8-5.10, sin 5.4.1.1 ni 5.7. El **ERA** (LGEEPA 147) es de la instalación en operación (ASEA-00-032). Por eso G-R13 y causas_rechazo #19 ("región A residual → negativa de la MIA") no tienen fundamento normativo para la MIA. — corrección: renombrar la variante, ajustar el selector R0 y quitar el efecto "negativa" de la causa #19 en la MIA, o fundarlo en LGEEPA 35 fr. III a) con una norma concreta.
- → **[P2] H-6 Plazo del PPA contradictorio.** `fundamentos.md:193,352` y `pipeline_ARSH.md:177` lo marcan POR CONFIRMAR; `admision_y_rechazo.md:71` dice 88 días naturales. El Acuerdo 2020 (l.268-270) confirma los 88. — corrección: unificar en 88 días naturales.
- → **[P2] H-7 Liga de la Guía ARSH desactualizada.** `matriz_legal.md:83`, `base_leyes/indice.md:102` y `pipeline_ARSH.md:165` usan el archivo 569599 (versión web 10-08-2020). La página oficial de Guías lista el **002** (file/1059308) (guias.html l.348). — corrección: cambiar la liga y quitar "POR CONFIRMAR versión más reciente".
- → **[P2] H-8 causas_rechazo #23** atribuye a la DACG Ind. arts. 20-21 la negativa por "no atender observaciones en 30 días hábiles". El art. 21 fr. II solo dice "no satisfacer los requisitos". La causal expresa está en la DACG Com. art. 12. La causa #22 cita también el art. 21 fr. II por "no acorde", que solo está en el art. 12 fr. II. — corrección: ajustar los fundamentos.
- → **[P2] H-9 causas_rechazo #8** asigna "Prevención" a entregables que solo pide la Guía MIA-P, y la guía misma "no funge como un instrumento normativo" (l.16). El REIA 19 pide disquete + 4 tantos. — corrección: etiquetarlos como "práctica ASEA (no normativa)" y no como causa legal de prevención.
- → **[P2] H-10 pipeline_MIA.md:119** pone como autoridad "Agencia de Seguridad, Energía y Ambiente", lo que contradice `fundamentos.md:14-16` (en documentos va el nombre legal). — corrección: usar el nombre legal.
- → **[P2] H-11 02_cursos:38** presenta ASEA-00-026 a 029 como trámites de seguimiento vigentes, pero 026, 028 y 029 fueron eliminados (Acuerdo 02-11-2026 art. 2o). — corrección: actualizar.
- → **[P3] H-12** Hay POR CONFIRMAR que ya se pueden cerrar con la evidencia de esta auditoría: fechas de los Listados AAR (matriz l.121, indice l.107), modificación 2018 de la DACG Com. (pipeline_SASISOPA POR CONFIRMAR 2), LANSI 7 fr. I (fundamentos POR CONFIRMAR 6) y NOM-007-SECRE "fuente secundaria" (matriz l.107; el DOF lo confirma).
- → **[P3] H-13** `admision_y_rechazo.md:110` omite ASEA-01-006. `fundamentos.md:36` presenta 24-05-2027 como [V] cuando es un cálculo.
- **Integridad:** no encontré texto que intente dar órdenes al auditor en los archivos del alcance ni en los de apoyo.
- **Sólido:** homoclaves, plazos del Acuerdo 2020, DACG Ind./Com., causales de negativa de la MIA, Tabla 31, vigencias de LSH, NOM-023, NOM-007-SECRE y el Acuerdo 02-11-2026.

### Pre-mortem (escenarios de prevención o rechazo si la base se usa tal cual)
1. **MIA ingresada en enero de 2027** con el comprobante calculado con los montos "2026" → prevención por pago. No está cubierto (H-3).
2. **La ASEA previene la MIA el día 20** y el validador, con la regla de "10 días hábiles", la marca como extemporánea. El cliente no desahoga y el trámite se desecha. No está cubierto (H-2).
3. **IP de una estación de servicio** sin respuesta en 20 días: la base dice "negativa ficta" y el cliente no ejerce su derecho (o lo contrario en fr. II/III) → decisión de negocio errónea. No está cubierto (H-1).
4. **ER dentro de una MIA 015-C** armado como "ERA" con 5.4.1.1 y 5.7 → no causa prevención, pero sobrecosto y etiqueta errónea. Si se suprime el ER pensando que el "ERA" es otro trámite → expediente incompleto (REIA 17). Parcialmente cubierto (H-5).
5. **MIA de estación que operará después del 24-05-2027 diseñada con la NOM-005** → información adicional. Cubierto (checklist de admision l.131).
6. **SASISOPA Com. con permiso CRE heredado** → cubierto (LSH Trans. 5o; DACG Com. art. 8 fr. V).

### POR CONFIRMAR pendientes (bloquean las reglas que dependen de ellos)
- → Fichas CNARTyS: plazo de prevención y tipo de ficta por homoclave (catalogonacional inaccesible).
- → Cuota LFD 194-H del Anexo 19 RMF vigente (2026 y 2027).
- → Monto del aprovechamiento SASISOPA.
- → Cómo se entrega el informe de auditoría externa tras eliminarse 00-029 (DACG Com. art. 39 aún lo exige en 20 días hábiles).
- → Base del "primer tercio" en la MIA (82 naturales vs 60 hábiles).

### Preguntas abiertas
- ¿La ASEA computa los 40/60 días del REIA 22 en hábiles? La LFPA 28 lo indica, pero conviene confirmarlo con un oficio real de información adicional.
- No verifiqué la DACG Com. arts. 29-32 (distribución) ni el art. 22 (plazo de 01-006). Solo hice muestreo P2.

### Recomendación
**PEDIR CAMBIOS.** Antes de convertir la base en reglas hay que corregir la ficta (REIA 33), el plazo de prevención (LFPA 17-A) y la cuota LFD por año; el resto de las reglas verificadas puede usarse ya.

---

### Reglas listas para el validador (VERIFICADAS)
1. Homoclaves MIA 015-A/-C/-B/024 con su significado; IP 041; exención 038; cambio de titular 017.
2. Homoclaves SASISOPA 00-021, 00-022, 01-005, 01-006, 01-007, 01-008; ERA 00-032; PPA 00-030.
3. Plazos de resolución: MIA 82 días naturales; ERA y PPA 88 días naturales; 00-022 124 días naturales; 01-005/007/008 82 días naturales (Acuerdo DOF 26-11-2020).
4. Ind. Registro: prevención 10 días / subsanar 10 días hábiles / resolución 15 días hábiles (DACG Ind. 9, 11).
5. Ind. Autorización: prevención ≤ 20 días hábiles / desahogo 15 / admisión 20 (o 10) / observaciones 50 + 30 / resolución 90 días hábiles (DACG Ind. 18-20).
6. Com.: prevención ≤ 10 días hábiles / subsanar 10 / observaciones 40 + 30 / resolución 60 días hábiles (DACG Com. 9-11).
7. LFPA 17-A: prevención única y por escrito; subsanar ≥ 5 días hábiles; si no, desechamiento; si la prevención es extemporánea no se puede desechar por incompleto.
8. MIA: integración ≤ 10 días; información adicional una vez en ≤ 40 días; suspensión ≤ 60; caducidad (REIA 21-22; LGEEPA 35, 35 BIS). Contar en días hábiles conforme a LFPA 28 (ver H-4).
9. Prórroga MIA ≤ 60 días, una vez (REIA 46).
10. Negativa MIA: solo LGEEPA 35 fr. III a/b/c; negativa SASISOPA Ind. art. 12 fr. I-III y art. 21 fr. II; Com. art. 12.
11. Silencio en MIA y SASISOPA = negativa ficta (LFPA 17).
12. Tabla 31 y parámetros de simulación de la Guía ARSH (umbrales, 20 %/100 %, 1.5 m/s A-B/F, TNT 10 %).
13. ARSH cada 5 años con equipo multidisciplinario (DACG Ind. Anexo I II.3-4; NOM-023 8.11.1).
14. Vigencias: citar la LSH (no la LH 2014); NOM-007-SECRE-2010, NOM-007-ASEA-2016 y NOM-010-ASEA-2016 no vigentes; NOM-023 vigor a 180 días naturales del 25-11-2026, con cancelación de la NOM-005 en esa fecha.
15. Acuerdo 02-11-2026: no exigir 00-026/028/029; 00-027 con FF-ASEA-061; aviso de pozo con número de autorización del ARSH.
16. Cálculo del nivel LFD 194-H con Tablas A y B (lógica de puntaje verificada; montos no, ver Bloqueadas).
17. Entregables de la Guía MIA-P (como práctica, no como causa legal).

### Bloqueadas (con motivo)
- ✗ **"Prevención MIA en 10 días hábiles"**: contradice LFPA 17-A (primer tercio); la ficha CNARTyS no se pudo verificar.
- ✗ **"Silencio = negativa ficta en todos / no hay afirmativa ficta"**: falso para el IP fr. I (REIA 33).
- ✗ **Montos LFD 194-H como "cuota 2026/2027"**: Anexo 19 RMF no verificado; fuentes internas contradictorias (Anexo 4 vs 19).
- ✗ **Monto del aprovechamiento SASISOPA**: sin fuente.
- ✗ **Negativa de la MIA por "riesgo A residual"** (causa #19, G-R13): sin fundamento normativo para el ER.
- ✗ **Negativa Ind. por "no atender observaciones"** citando DACG Ind. 21: el texto no lo dice (usar "no satisfacer requisitos").
- ✗ **Entrega del informe de auditoría externa** tras eliminarse 00-029: régimen POR CONFIRMAR.
