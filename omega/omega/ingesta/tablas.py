"""Interpretación de tablas (de PDF, DOCX o XLSX) en candidatos del expediente.

Reconoce por encabezados: cuadro de construcción (vértices UTM o geográficos),
inventario de sustancias, lista de equipos, nodos de proceso y receptores.
"""

from __future__ import annotations

from typing import Any

from omega.expediente.modelo import Fuente

from .base import (ESTADO_FISICO, Candidato, Extraccion, es_cas, mapear, norm, parse_cantidad,
                   parse_numero, unidad_de_encabezado)

CONF_TABLA = 0.9
TIPO_RECEPTOR = {"escuela": "escuela", "primaria": "escuela", "secundaria": "escuela", "hospital": "hospital",
                 "clinica": "hospital", "guarderia": "guarderia", "vivienda": "vivienda", "casa": "vivienda",
                 "habitacional": "vivienda", "templo": "centro_reunion", "mercado": "centro_reunion",
                 "industria": "industria", "rio": "cuerpo_agua", "arroyo": "cuerpo_agua", "presa": "cuerpo_agua",
                 "area natural": "anp", "anp": "anp"}

# campo -> (palabras que deben estar todas en el encabezado, tipo)
COLUMNAS = {
    "sustancias": [
        ("cas", ["cas"], "cas"),
        ("nombre", ["sustancia"], "texto"),
        ("nombre", ["nombre"], "texto"),
        ("inventario_maximo", ["inventario"], "cantidad"),
        ("inventario_maximo", ["cantidad", "max"], "cantidad"),
        ("estado_fisico", ["estado"], "estado"),
        ("presion_operacion", ["presion"], "cantidad"),
        ("temperatura_operacion", ["temperatura"], "cantidad"),
        ("densidad_kg_m3", ["densidad"], "numero"),
        ("hds", ["hds"], "texto"),
    ],
    "equipos": [
        ("tag", ["tag"], "texto"),
        ("tag", ["clave"], "texto"),
        ("tipo", ["tipo"], "texto"),
        ("tipo", ["descripcion"], "texto"),
        ("capacidad", ["capacidad"], "cantidad"),
        ("presion_diseno", ["presion", "diseno"], "cantidad"),
        ("presion_operacion", ["presion", "operacion"], "cantidad"),
        ("temperatura_diseno", ["temperatura", "diseno"], "cantidad"),
        ("temperatura_operacion", ["temperatura", "operacion"], "cantidad"),
        ("presion_diseno", ["p", "diseno"], "cantidad"),
        ("presion_operacion", ["p", "operacion"], "cantidad"),
        ("temperatura_diseno", ["t", "diseno"], "cantidad"),
        ("temperatura_operacion", ["t", "operacion"], "cantidad"),
        ("sustancia", ["sustancia"], "texto"),
        ("sustancia", ["producto"], "texto"),
    ],
    "nodos": [
        ("id", ["nodo"], "texto"),
        ("descripcion", ["descripcion"], "texto"),
        ("intencion_diseno", ["intencion"], "texto"),
        ("dti", ["dti"], "texto"),
        ("equipos", ["equipos"], "lista"),
    ],
    "receptores": [
        ("nombre", ["receptor"], "texto"),
        ("nombre", ["nombre"], "texto"),
        ("tipo", ["tipo"], "receptor_tipo"),
        ("distancia_m", ["distancia"], "cantidad_m"),
        ("poblacion", ["poblacion"], "numero"),
        ("lat", ["latitud"], "numero"),
        ("lon", ["longitud"], "numero"),
    ],
}
CLAVE = {"sustancias": None, "equipos": "tag", "nodos": "id", "receptores": "nombre"}


def _palabras(h: str) -> set[str]:
    import re
    return set(re.findall(r"[a-z0-9]+", norm(h)))


def _contiene(h: str, palabras: list[str]) -> bool:
    ws = _palabras(h)
    return all(p in ws or any(w.startswith(p) and len(p) > 2 for w in ws) for p in palabras)


def _tipo_tabla(enc: list[str]) -> str | None:
    hs = [norm(h) for h in enc]
    tiene = lambda *ps: any(_contiene(h, list(ps)) for h in hs)  # noqa: E731
    if (tiene("este") or tiene("x")) and (tiene("norte") or tiene("y")) and (tiene("vertice") or tiene("punto") or tiene("v") or len(hs) <= 3):
        return "vertices_utm"
    if tiene("latitud") and tiene("longitud") and (tiene("vertice") or tiene("punto")):
        return "vertices_geo"
    if tiene("nodo"):
        return "nodos"
    if tiene("tag") or (tiene("clave") and tiene("capacidad")):
        return "equipos"
    if tiene("receptor"):
        return "receptores"
    if tiene("sustancia") or tiene("cas"):
        return "sustancias"
    return None


def _mapear_columnas(tipo: str, enc: list[str]) -> dict[int, tuple[str, str, str | None]]:
    usados: dict[int, tuple[str, str, str | None]] = {}
    campos_tomados: set[str] = set()
    for campo, palabras, t in COLUMNAS[tipo]:
        if campo in campos_tomados:
            continue
        for i, h in enumerate(enc):
            if i in usados or not h:
                continue
            if _contiene(h, palabras):
                usados[i] = (campo, t, unidad_de_encabezado(h))
                campos_tomados.add(campo)
                break
    return usados


def _encabezado(filas: list[list[Any]]) -> int | None:
    for i, f in enumerate(filas[:4]):
        if _tipo_tabla([str(c or "") for c in f]):
            return i
    return None


def interpretar_tabla(filas: list[list[Any]], archivo: str, pagina: int | None = None,
                      etiqueta: str = "tabla", contexto: dict | None = None,
                      extractor: str = "tabla") -> Extraccion:
    out = Extraccion()
    filas = [list(f) for f in filas if f and any(c not in (None, "") for c in f)]
    i0 = _encabezado(filas)
    if i0 is None:
        return out
    enc = [str(c or "").replace("\n", " ") for c in filas[i0]]
    tipo = _tipo_tabla(enc)
    cuerpo = filas[i0 + 1:]

    def fuente(fila: int | None = None, original: Any = None) -> Fuente:
        ub = f"{etiqueta}" + (f", fila {fila}" if fila is not None else "")
        return Fuente(archivo=archivo, pagina=pagina, ubicacion=ub, extractor=extractor, confianza=CONF_TABLA,
                      texto_original=None if original is None else str(original)[:300])

    if tipo in ("vertices_utm", "vertices_geo"):
        return _vertices(tipo, enc, cuerpo, contexto or {}, fuente, out)

    columnas = _mapear_columnas(tipo, enc)
    for n, fila in enumerate(cuerpo, start=i0 + 2):
        valores: dict[str, Any] = {}
        for idx, (campo, t, u) in columnas.items():
            crudo = fila[idx] if idx < len(fila) else None
            if crudo in (None, ""):
                continue
            v = _convertir(crudo, t, u)
            if v is None:
                out.avisos.append(f"{archivo}: {etiqueta} fila {n}: no se pudo leer {enc[idx]!r} = {crudo!r}")
                continue
            valores[campo] = v
        if tipo == "sustancias":
            clave = valores.get("cas") or valores.get("nombre")
        else:
            clave = valores.get(CLAVE[tipo])
        if not clave:
            continue
        f = fuente(n, " | ".join(str(c) for c in fila if c not in (None, "")))
        for campo, v in valores.items():
            out.candidatos.append(Candidato(f"{tipo}[{clave}].{campo}", v, f))
    return out


def _convertir(crudo: Any, t: str, unidad_col: str | None):
    s = str(crudo).strip()
    if t == "texto":
        return " ".join(s.split()) or None
    if t == "cas":
        return s if es_cas(s) else None
    if t == "cantidad":
        return parse_cantidad(crudo, unidad_col)
    if t == "cantidad_m":
        c = parse_cantidad(crudo, unidad_col or "m")
        return None if c is None else c["valor"] * {"m": 1, "km": 1000}.get(c["unidad"], 1)
    if t == "numero":
        return parse_numero(crudo)
    if t == "estado":
        return mapear(s, ESTADO_FISICO)
    if t == "receptor_tipo":
        return mapear(s, TIPO_RECEPTOR) or "otro"
    if t == "lista":
        return [x.strip() for x in s.replace(";", ",").split(",") if x.strip()]
    return None


def _vertices(tipo, enc, cuerpo, ctx, fuente, out: Extraccion) -> Extraccion:
    hs = [norm(h) for h in enc]

    def col(*opciones):
        for o in opciones:
            for i, h in enumerate(hs):
                if _contiene(h, [o]):
                    return i
        return None

    iid = col("vertice", "punto", "v")
    if tipo == "vertices_utm":
        ix, iy = col("este", "x"), col("norte", "y")
    else:
        ix, iy = col("longitud"), col("latitud")
    verts = []
    for fila in cuerpo:
        x = parse_numero(fila[ix]) if ix is not None and ix < len(fila) else None
        y = parse_numero(fila[iy]) if iy is not None and iy < len(fila) else None
        if x is None or y is None:
            continue
        vid = str(fila[iid]).strip() if iid is not None and fila[iid] not in (None, "") else None
        verts.append((vid, x, y))
    if len(verts) < 3:
        out.avisos.append(f"{fuente().archivo}: tabla de vértices con menos de 3 puntos")
        return out
    if (verts[0][1], verts[0][2]) != (verts[-1][1], verts[-1][2]):
        verts.append(verts[0])  # el cuadro de construcción no repite el vértice inicial
    f = fuente(None, f"{len(verts) - 1} vértices")
    if tipo == "vertices_utm":
        if "zona" not in ctx or "datum" not in ctx:
            out.avisos.append(f"{f.archivo}: cuadro de construcción sin zona UTM o datum declarados; no se usa")
            return out
        valor = {"zona": ctx["zona"], "hemisferio": ctx.get("hemisferio", "N"), "datum": ctx["datum"],
                 "vertices": [{"id": i, "este": x, "norte": y} for i, x, y in verts]}
        out.candidatos.append(Candidato("ubicacion.poligono_utm", valor, f))
    else:
        valor = {"datum": ctx.get("datum", "WGS84"),
                 "vertices": [{"id": i, "lat": y, "lon": x} for i, x, y in verts]}
        out.candidatos.append(Candidato("ubicacion.poligono_geo", valor, f))
    return out
