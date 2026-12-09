# Cómo correr O.M.E.G.A. en tu laptop (piloto)

**En una línea:** instala Python 3.13, instala O.M.E.G.A. una vez y ábrelo con doble clic en `iniciar_omega.bat`.

## 1 · Instalar (una sola vez, ~10 min)
→ Instala **Python 3.13** desde python.org y marca "Add Python to PATH".
→ Abre una terminal en la carpeta del repo (`Claude`) y corre:
```
python -m venv .venv
.venv\Scripts\python -m pip install -e omega
```
→ **Borrador HAZOP con Claude (opcional):** guarda tu llave como variable de entorno de Windows `ANTHROPIC_API_KEY`. Nunca la escribas en un archivo del repo.

## 2 · Abrir
→ Doble clic en `omega\iniciar_omega.bat`. Se abre en el navegador.

## 3 · Recorrido del piloto
1. **Datos:** crea el expediente y sube los archivos del proyecto (PDF, Word, Excel, KML/KMZ, SHP).
2. **Conflictos (HITL 1):** decide qué dato vale cuando dos archivos no coinciden. Pon tu nombre.
3. **Faltantes:** captura lo que falte con el formulario (ruta, valor, persona).
4. **HAZOP (HITL 2):** descarga la plantilla o pide el borrador a Claude; tu equipo lo revisa y lo importas con "confirmo".
5. **Riesgo (HITL 3):** exporta el Excel de escenarios, córrelo en PHAST/EFFECTS e importa los radios con "confirmo".
6. **MIA, ARSH/PPA y SASISOPA:** genera y descarga.
7. **Validar:** si dice **NO EXPORTAR**, la lista dice exactamente qué falta. Nada sale con fallas.

## Lo que todavía no hace
→ La matriz de riesgo no tiene fuente: el ARSH sale bloqueado hasta cargar tu documento (`--escalas`).
→ No lee PDF escaneados (sin OCR).
→ Firmas, pago de derechos e ingreso a ASEA siguen siendo tuyos (HITL 5).
