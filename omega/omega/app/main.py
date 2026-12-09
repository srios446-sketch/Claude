"""App local de O.M.E.G.A. (H8): `omega app`. Solo llama a las funciones que ya usa el CLI."""
from __future__ import annotations

import io
import zipfile
from pathlib import Path

import streamlit as st

from omega.expediente.io import NOMBRE_ARCHIVO, cargar, guardar, resumen
from omega.expediente.modelo import Instrumento, TipoInstalacion, _get

st.set_page_config(page_title="O.M.E.G.A.", layout="wide")
st.title("O.M.E.G.A. · expediente de proyecto")


def _fuentes(p) -> str:
    return "; ".join(f"{f.archivo}" + (f" p.{f.pagina}" if f.pagina else "") + (f" ({f.ubicacion})" if f.ubicacion else "")
                     for f in (p.fuentes if p else []))


def _zip_bytes(carpeta: Path) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(carpeta.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(carpeta))
    return buf.getvalue()


# ---------------------------------------------------------------- 1. proyecto
with st.sidebar:
    st.header("Expediente")
    carpeta_txt = st.text_input("Carpeta de trabajo", value=str(Path.home() / "omega_expedientes" / "proyecto"), key="carpeta")
    nombre = st.text_input("Nombre del proyecto (solo al crear)", key="nombre_proyecto")
    tipo = st.selectbox("Tipo de instalación (solo al crear)", [""] + [t.value for t in TipoInstalacion], key="tipo")
    carpeta = Path(carpeta_txt).expanduser()
    ruta = carpeta / NOMBRE_ARCHIVO
    if st.button("Crear expediente", disabled=ruta.exists(), key="crear"):
        from omega.cli import main as cli
        carpeta.mkdir(parents=True, exist_ok=True)
        cli(["--expediente", str(ruta), "nuevo"] + (["--nombre", nombre] if nombre else []) + (["--tipo", tipo] if tipo else []))
    if ruta.exists():
        st.success("Expediente abierto")

if not ruta.exists():
    st.info("Escribe la carpeta de trabajo y pulsa **Crear expediente** (o escribe una carpeta que ya tenga uno para abrirlo).")
    st.stop()

exp = cargar(ruta)
st.caption(f"Proyecto: **{exp.proyecto.nombre or 'SIN NOMBRE'}** · {ruta}")
persona = st.sidebar.text_input("Tu nombre (quien confirma)", key="persona")
t_datos, t_falt, t_riesgo, t_haz, t_mia, t_arsh, t_sas, t_val = st.tabs(
    ["Datos", "Faltantes", "Riesgo", "HAZOP", "MIA", "ARSH/PPA", "SASISOPA", "Validar"])

# ---------------------------------------------------------------- 2. datos y conflictos (HITL 1)
with t_datos:
    subidos = st.file_uploader("Sube archivos del proyecto", accept_multiple_files=True, key="archivos",
                               type=["pdf", "docx", "xlsx", "xlsm", "kml", "kmz", "zip"])
    if st.button("Procesar archivos", disabled=not subidos, key="ingesta"):
        from omega.ingesta import consolidar, extraer_carpeta
        entrada = carpeta / "entrada"
        entrada.mkdir(exist_ok=True)
        for s in subidos:
            if s.name.lower().endswith(".zip"):  # SHP zip
                zipfile.ZipFile(io.BytesIO(s.getvalue())).extractall(entrada / Path(s.name).stem)
            else:
                (entrada / Path(s.name).name).write_bytes(s.getvalue())
        ext = extraer_carpeta(entrada)
        res = consolidar(exp, ext.candidatos)
        guardar(res.expediente, ruta)
        st.success(f"{len(ext.candidatos)} datos extraídos · {len(res.aplicados)} aplicados · "
                   f"{len(res.conflictos_nuevos)} conflictos nuevos · {len(res.rechazados)} rechazados")
        for campo, msg in res.rechazados:
            st.error(f"{campo}: {msg}")
        for a in ext.avisos:
            st.warning(a)
        exp = cargar(ruta)

    st.subheader("Datos extraídos y su procedencia")
    filas = [{"Campo": r, "Valor": str(_get(exp, r)), "Fuente": _fuentes(p),
              "Confirmado por": p.confirmado_por or ("" if not p.confirmado_hitl1 else "sí")}
             for r, p in exp.procedencia.items()]
    st.dataframe(filas, use_container_width=True)
    pend = exp.pendientes_hitl1()
    if st.button(f"Confirmar los {len(pend)} datos pendientes", disabled=not (pend and persona.strip()), key="conf_todo"):
        for r in pend:
            exp.confirmar(r, persona.strip())
        guardar(exp, ruta)
        st.rerun()
    if pend and not persona.strip():
        st.caption("Escribe tu nombre en la barra lateral para confirmar.")

    st.subheader("Capturar un dato")
    c1, c2 = st.columns(2)
    d_ruta = c1.text_input("Ruta (p. ej. ubicacion.direccion, sustancias.0.hds)", key="d_ruta")
    d_valor = c2.text_input("Valor (texto, o JSON para fechas, números, objetos)", key="d_valor")
    d_conf = st.checkbox("Confirmo el dato (HITL 1) / sobrescribir uno confirmado", key="d_conf")
    if st.button("Guardar dato", disabled=not (d_ruta.strip() and persona.strip()), key="d_guardar"):
        from omega.expediente.dato import ErrorDato, poner
        try:
            nuevo, canon = poner(exp, d_ruta, d_valor, persona, confirmo=d_conf)
            guardar(nuevo, ruta)
            st.success(f"{canon} guardado")
            exp = nuevo
        except ErrorDato as e:
            st.error(str(e))

    st.subheader("Conflictos")
    confl = exp.conflictos_pendientes()
    st.write(f"Pendientes: **{len(confl)}**")
    for c in confl:
        st.markdown(f"**{c.id} · {c.campo}** — {c.motivo}")
        for i, o in enumerate(c.opciones):
            a, b = st.columns([5, 1])
            a.write(f"`{o.valor}` ← {'; '.join(f.archivo for f in o.fuentes)}")
            if b.button("Es este", key=f"res_{c.id}_{i}", disabled=not persona.strip()):
                from omega.ingesta import resolver_conflicto
                guardar(resolver_conflicto(exp, c.id, persona=persona.strip(), opcion=i), ruta)
                st.rerun()

# ---------------------------------------------------------------- 3. faltantes
with t_falt:
    for ins in Instrumento:
        falt = exp.faltantes(ins)
        st.subheader(f"{ins.value}: {len(falt)} faltantes")
        if falt:
            st.dataframe([{"Campo": f.ruta, "Qué falta": f.descripcion, "Insumo": f.insumo} for f in falt],
                         use_container_width=True)
        else:
            st.success("Nada falta")

# ---------------------------------------------------------------- 4. riesgo (HITL 3)
with t_riesgo:
    xlsx = carpeta / "escenarios_phast.xlsx"
    if st.button("Generar Excel de escenarios (PHAST/EFFECTS)", key="escenarios"):
        from omega.consecuencias.escenarios import exportar_excel, generar_escenarios
        exp.escenarios = generar_escenarios(exp)
        guardar(exp, ruta)
        exportar_excel(exp.escenarios, xlsx)
        st.success(f"{len(exp.escenarios)} escenarios generados")
    if xlsx.exists():
        st.download_button("Descargar escenarios_phast.xlsx", xlsx.read_bytes(), "escenarios_phast.xlsx", key="dl_esc")
    res_arch = st.file_uploader("Sube los resultados de PHAST/EFFECTS (Excel/CSV)", type=["xlsx", "csv"], key="resultados")
    quien = st.text_input("Quién corrió PHAST/EFFECTS", key="quien_phast")
    ok3 = st.checkbox("Confirmo que estos resultados salen de PHAST/EFFECTS (HITL 3)", key="ok3")
    if st.button("Importar resultados", disabled=not res_arch, key="importar"):
        from omega.consecuencias.resultados import ErrorResultados, importar
        destino = carpeta / "resultados" / Path(res_arch.name).name
        destino.parent.mkdir(exist_ok=True)
        destino.write_bytes(res_arch.getvalue())
        try:
            guardar(importar(exp, destino, quien, confirmado=ok3), ruta)
            st.success("Resultados guardados")
            exp = cargar(ruta)
        except ErrorResultados as e:
            st.error(f"RECHAZADO: {e}")
    from omega.consecuencias.verificador import verificar
    vf = verificar(exp)
    if vf:
        st.dataframe([{"Escenario": f.escenario, "Métrica": f.metrica, "PHAST/EFFECTS (m)": f.importado_m,
                       "Verificador (m)": f.verificador_m, "Dif. %": f.dif_pct, "Estado": f.estado} for f in vf],
                     use_container_width=True)
        st.write(f"REVISAR: **{sum(f.estado == 'REVISAR' for f in vf)}** de {len(vf)} (el verificador no corrige nada)")

# ---------------------------------------------------------------- 5a. HAZOP (HITL 2)
with t_haz:
    import os
    from omega.arsh.hazop import ErrorHazop, importar as importar_hazop, plantilla as plantilla_hazop
    hdir = carpeta / "hazop"
    hdir.mkdir(exist_ok=True)
    pl = plantilla_hazop(exp, hdir / "hazop_plantilla.xlsx")
    st.download_button("Descargar plantilla HAZOP", pl.read_bytes(), pl.name, key="dl_hz_pl")
    hay_llave = bool(os.environ.get("ANTHROPIC_API_KEY"))
    if st.button("Borrador con Claude", disabled=not hay_llave, key="hz_borrador"):
        from omega.arsh.borrador import ErrorBorrador, borrador_hazop
        try:
            filas = borrador_hazop(exp)
            plantilla_hazop(exp, hdir / "hazop_borrador.xlsx", filas=filas)
            st.success(f"Borrador de {len(filas)} filas (BORRADOR IA, nada confirmado).")
        except ErrorBorrador as e:
            st.error(f"NO SE GENERÓ: {e}")
    if not hay_llave:
        st.caption("Falta la variable de entorno ANTHROPIC_API_KEY: el borrador con Claude está deshabilitado.")
    bor = hdir / "hazop_borrador.xlsx"
    if bor.exists():
        st.download_button("Descargar borrador HAZOP", bor.read_bytes(), bor.name, key="dl_hz_bor")
    hz_arch = st.file_uploader("Sube el HAZOP llenado (.xlsx)", type=["xlsx"], key="hz_archivo")
    hz_quien = st.text_input("Quién confirma (facilitó la sesión HAZOP)", key="hz_quien")
    hz_ok = st.checkbox("Confirmo que esta tabla sale de la sesión HAZOP (HITL 2)", key="hz_ok")
    if st.button("Importar HAZOP", disabled=not hz_arch, key="hz_importar"):
        destino = hdir / Path(hz_arch.name).name
        destino.write_bytes(hz_arch.getvalue())
        try:
            guardar(importar_hazop(exp, destino, hz_quien, confirmado=hz_ok), ruta)
            st.success("HAZOP guardado")
            exp = cargar(ruta)
        except ErrorHazop as e:
            st.error(f"RECHAZADO: {e}")
    st.write(f"Desviaciones en el expediente: **{len(exp.hazop)}**")

# ---------------------------------------------------------------- 5b. MIA
with t_mia:
    if st.button("Generar MIA", key="gen_mia"):
        from omega.mia import DatosFaltantes, generar_mia
        try:
            r = generar_mia(exp, carpeta / "salida" / "mia")
            st.session_state["mia"] = {k: v for k, v in r.items() if k in ("docx", "leopold", "shp", "kml", "reporte", "hitl", "faltantes")}
        except DatosFaltantes as e:
            st.session_state.pop("mia", None)
            st.error(f"NO SE GENERÓ: {e}")
    if "mia" in st.session_state:
        r = st.session_state["mia"]
        for k in ("docx", "leopold", "shp", "kml", "reporte"):
            if r.get(k) and Path(r[k]).exists():
                st.download_button(f"Descargar {Path(r[k]).name}", Path(r[k]).read_bytes(), Path(r[k]).name, key=f"dl_mia_{k}")
        st.subheader(f"Secciones HITL pendientes: {len(r['hitl'])}")
        st.dataframe(r["hitl"], use_container_width=True)
        st.write(f"Datos faltantes: **{len(r['faltantes'])}**")

# ---------------------------------------------------------------- 5c. ARSH / PPA
with t_arsh:
    for nom, fn_nom in (("ARSH", "generar_arsh"), ("PPA", "generar_ppa")):
        if st.button(f"Generar {nom}", key=f"gen_{nom}"):
            from omega.arsh import generador
            from omega.arsh.radios import SinResultadosConfirmados
            from omega.sasisopa import DatosFaltantes
            try:
                r = getattr(generador, fn_nom)(exp, carpeta / "salida" / nom.lower())
                st.session_state[nom] = {"archivos": [r["docx"], r["reporte"]], "hitl": r["hitl"], "faltantes": r["faltantes"]}
            except (DatosFaltantes, SinResultadosConfirmados) as e:
                st.session_state.pop(nom, None)
                st.error(f"NO SE GENERÓ {nom}: {e}")
        if nom in st.session_state:
            r = st.session_state[nom]
            for a in r["archivos"]:
                st.download_button(f"Descargar {Path(a).name}", Path(a).read_bytes(), Path(a).name, key=f"dl_{nom}_{Path(a).name}")
            st.write(f"{nom}: secciones HITL **{len(r['hitl'])}** · datos faltantes **{len(r['faltantes'])}**")

# ---------------------------------------------------------------- 5. SASISOPA
with t_sas:
    reg = st.radio("Régimen", ["comercial", "industrial"], horizontal=True, key="regimen")
    if st.button("Generar paquete SASISOPA", key="sasisopa"):
        from omega.sasisopa import DatosFaltantes, generar_paquete
        try:
            r = generar_paquete(exp, carpeta / "salida" / "sasisopa", reg)
            st.success(f"{len(r['documentos'])} documentos y matriz generados")
        except DatosFaltantes as e:
            st.error(str(e))
    z = carpeta / "salida" / "sasisopa" / "paquete_sasisopa.zip"
    zips = sorted((carpeta / "salida" / "sasisopa").glob("*.zip")) if z.parent.exists() else []
    if zips:
        st.download_button(f"Descargar {zips[-1].name}", zips[-1].read_bytes(), zips[-1].name, key="dl_sas")

# ---------------------------------------------------------------- 6. validar
with t_val:
    ins_v = st.selectbox("Instrumento", ["MIA", "ARSH", "ERA", "PPA", "SASISOPA"], key="ins_val")
    if st.button("Correr compuerta", key="validar"):
        from omega.validador import NO_EXPORTAR, compuerta
        rep = compuerta(exp, carpeta, ins_v)
        st.session_state["reporte"] = (rep.resultado, rep.a_markdown(), rep.resultados)
    if "reporte" in st.session_state:
        resultado, md, reglas = st.session_state["reporte"]
        (st.error if resultado == "NO_EXPORTAR" else st.success)(resultado)
        fallan = [x for x in reglas if x.estado == "FALLA"]
        if fallan:
            st.subheader(f"Reglas que fallan ({len(fallan)})")
            st.dataframe([{"Regla": f"{x.id} {x.titulo}", "Severidad": x.severidad, "Evidencia": x.evidencia} for x in fallan],
                         use_container_width=True)
        st.dataframe([{"Regla": f"{x.id} {x.titulo}", "Estado": x.estado, "Evidencia": x.evidencia} for x in reglas],
                     use_container_width=True)
        st.markdown(md)
        salida = carpeta / "salida"
        st.download_button("Descargar paquete (.zip)", _zip_bytes(salida) if salida.exists() else b"", "paquete_omega.zip",
                           disabled=resultado == "NO_EXPORTAR" or not salida.exists(), key="dl_paq")
