"""Funciones para obtener fotos de plantas desde GBIF (observaciones de iNaturalist).

Se usan desde notebooks/01_datos.ipynb. Cada función hace una sola cosa,
para que se pueda leer y probar por separado.
"""

from __future__ import annotations

import time
from pathlib import Path

import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

API = "https://api.gbif.org/v1"


def _crear_sesion() -> requests.Session:
    """Sesión HTTP que reintenta sola cuando el servidor dice "esperá".

    - 429 (Too Many Requests): GBIF nos pide bajar el ritmo. En Colab pasa
      aunque hagamos pocos pedidos, porque muchas personas comparten las
      mismas direcciones IP de Google.
    - 500/502/503/504: fallas temporales del servidor.

    Espera exponencial: 2, 4, 8, 16... segundos (hasta 2 minutos), y si el
    servidor manda el encabezado Retry-After, respeta ese tiempo.
    """
    reintentos = Retry(
        total=8,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True,
    )
    sesion = requests.Session()
    sesion.mount("https://", HTTPAdapter(max_retries=reintentos))
    sesion.headers["User-Agent"] = "flora-patagonica-ia (proyecto educativo)"
    return sesion


SESION = _crear_sesion()

# Dataset de GBIF que contiene las observaciones de iNaturalist con
# "grado de investigación" (la identificación fue confirmada por la comunidad).
INATURALIST_DATASET = "50c9509d-22c7-4a22-a47d-8c48425ef4a7"

# Rectángulo aproximado de la Patagonia (Argentina y Chile).
# Latitud: de -56 (Cabo de Hornos) a -37 (norte de Neuquén). Es una
# simplificación: el límite real no es una línea recta.
LATITUD_PATAGONIA = "-56,-37"
PAISES = ["AR", "CL"]


def buscar_especie(nombre_cientifico: str) -> dict:
    """Busca el identificador (taxonKey) de una especie en el catálogo de GBIF.

    Devuelve un diccionario con la clave, el nombre aceptado y qué tan
    confiable fue la coincidencia. Si el nombre es un sinónimo, GBIF
    devuelve el nombre aceptado actualmente.
    """
    r = SESION.get(
        f"{API}/species/match",
        params={"name": nombre_cientifico, "kingdom": "Plantae"},
        timeout=30,
    )
    r.raise_for_status()
    d = r.json()
    return {
        "nombre_buscado": nombre_cientifico,
        "taxon_key": d.get("acceptedUsageKey") or d.get("usageKey"),
        "nombre_gbif": d.get("scientificName"),
        "estado": d.get("status"),          # ACCEPTED, SYNONYM, ...
        "tipo_coincidencia": d.get("matchType"),  # EXACT, FUZZY, NONE
        "confianza": d.get("confidence"),
    }


def _parametros_busqueda(taxon_key: int) -> dict:
    return {
        "taxonKey": taxon_key,
        "datasetKey": INATURALIST_DATASET,
        "mediaType": "StillImage",
        "country": PAISES,
        "decimalLatitude": LATITUD_PATAGONIA,
    }


def contar_observaciones(taxon_key: int) -> int:
    """Cuántas observaciones con foto hay de esa especie en la Patagonia."""
    params = _parametros_busqueda(taxon_key) | {"limit": 0}
    r = SESION.get(f"{API}/occurrence/search", params=params, timeout=30)
    r.raise_for_status()
    return r.json()["count"]


def _foto_tamano_medio(url: str) -> str:
    """iNaturalist guarda varias resoluciones. 'medium' (~500 px) alcanza
    para entrenar y pesa mucho menos que 'original'."""
    return url.replace("/original.", "/medium.")


def listar_fotos(taxon_key: int, maximo_observaciones: int = 400,
                 pausa: float = 1.0) -> pd.DataFrame:
    """Devuelve una tabla con una fila por foto: URL, licencia, autor, etc.

    GBIF entrega los resultados por páginas de hasta 300. Pedimos página
    por página hasta llegar al máximo o hasta que no haya más.
    """
    filas = []
    offset = 0
    while offset < maximo_observaciones:
        tam_pagina = min(300, maximo_observaciones - offset)
        params = _parametros_busqueda(taxon_key) | {"limit": tam_pagina, "offset": offset}
        r = SESION.get(f"{API}/occurrence/search", params=params, timeout=60)
        r.raise_for_status()
        datos = r.json()
        for obs in datos["results"]:
            for i, medio in enumerate(obs.get("media", [])):
                if medio.get("type") != "StillImage" or not medio.get("identifier"):
                    continue
                filas.append({
                    "taxon_key": taxon_key,
                    "especie": obs.get("species"),
                    "id_observacion": obs.get("key"),
                    "n_foto": i,
                    "url": _foto_tamano_medio(medio["identifier"]),
                    "licencia": medio.get("license") or obs.get("license"),
                    "autor": medio.get("rightsHolder") or medio.get("creator") or obs.get("recordedBy"),
                    "fecha": obs.get("eventDate"),
                    "latitud": obs.get("decimalLatitude"),
                    "longitud": obs.get("decimalLongitude"),
                    "pais": obs.get("countryCode"),
                    "enlace": obs.get("references"),
                })
        offset += tam_pagina
        if datos.get("endOfRecords"):
            break
        time.sleep(pausa)  # cortesía con el servidor
    return pd.DataFrame(filas)


def descargar_fotos(tabla: pd.DataFrame, carpeta: Path, pausa: float = 0.2) -> pd.DataFrame:
    """Descarga cada foto a carpeta/<especie>/<id_observacion>_<n_foto>.jpg.

    Si la foto ya existe, no la vuelve a bajar (se puede cortar y retomar).
    Devuelve la tabla con una columna nueva 'archivo' (vacía si falló).
    """
    carpeta = Path(carpeta)
    archivos = []
    for fila in tabla.itertuples():
        destino = carpeta / fila.especie.replace(" ", "_") / f"{fila.id_observacion}_{fila.n_foto}.jpg"
        destino.parent.mkdir(parents=True, exist_ok=True)
        if not destino.exists():
            try:
                r = SESION.get(fila.url, timeout=60)
                r.raise_for_status()
                destino.write_bytes(r.content)
                time.sleep(pausa)
            except requests.RequestException as e:
                print(f"No se pudo bajar {fila.url}: {e}")
                archivos.append(None)
                continue
        archivos.append(str(destino))
    return tabla.assign(archivo=archivos)


def dividir_por_observacion(tabla: pd.DataFrame, semilla: int = 42,
                            prop_validacion: float = 0.15,
                            prop_prueba: float = 0.15) -> pd.DataFrame:
    """Asigna cada foto a 'entrenamiento', 'validacion' o 'prueba'.

    Importante: se divide por OBSERVACIÓN, no por foto. Una misma
    observación suele tener varias fotos de la misma planta. Si una quedara
    en entrenamiento y otra en prueba, el modelo "ya habría visto" esa
    planta y la evaluación sería engañosamente buena (fuga de datos).
    """
    tabla = tabla.copy()
    tabla["conjunto"] = "entrenamiento"
    for _, grupo in tabla.groupby("especie"):
        obs = grupo["id_observacion"].drop_duplicates().sample(frac=1, random_state=semilla).tolist()
        n_val = round(len(obs) * prop_validacion)
        n_test = round(len(obs) * prop_prueba)
        val, test = set(obs[:n_val]), set(obs[n_val:n_val + n_test])
        tabla.loc[grupo.index[grupo["id_observacion"].isin(val)], "conjunto"] = "validacion"
        tabla.loc[grupo.index[grupo["id_observacion"].isin(test)], "conjunto"] = "prueba"
    return tabla
