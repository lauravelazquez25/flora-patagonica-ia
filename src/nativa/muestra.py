"""Una muestra chica de fotos para los cuadernos de estudio (`notebooks/estudio/`).

Los cuadernos de estudio explican las técnicas del proyecto sin necesitar las
10.000 fotos del Drive. Esta función baja unas pocas observaciones por especie
con las MISMAS funciones y decisiones del notebook 01: GBIF/iNaturalist,
fuera las licencias ND y división por observación.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from nativa import descarga_gbif

# Dos especies que el modelo confunde (lenga y ñire, ambas Nothofagus) y dos
# fáciles de distinguir (notro y amancay). Alcanza para ver aciertos y errores.
ESPECIES_MUESTRA = {
    'Lenga': 'Nothofagus pumilio',
    'Ñire': 'Nothofagus antarctica',
    'Notro': 'Embothrium coccineum',
    'Amancay': 'Alstroemeria aurea',
}


def bajar_muestra(carpeta: Path, especies: dict = ESPECIES_MUESTRA, maximo_observaciones: int = 60,
                  semilla: int = 42) -> pd.DataFrame:
    """Baja (o reutiliza) una muestra de fotos y devuelve su tabla.

    `especies` es {nombre común: nombre científico}. Las fotos quedan en
    `carpeta/fotos/` y la tabla en `carpeta/muestra.csv`. Si la tabla ya
    existe con esas especies, no baja nada: se puede volver a ejecutar sin costo.
    """
    carpeta = Path(carpeta)
    ruta_tabla = carpeta / 'muestra.csv'
    if ruta_tabla.exists():
        tabla = pd.read_csv(ruta_tabla)
        if set(especies) <= set(tabla['nombre_comun']):
            tabla = tabla[tabla['nombre_comun'].isin(especies)]
            return tabla[tabla['archivo'].map(lambda p: Path(p).exists())].reset_index(drop=True)

    partes = []
    for comun, cientifico in especies.items():
        clave = descarga_gbif.buscar_especie(cientifico)['taxon_key']
        print(f'{comun}: listando hasta {maximo_observaciones} observaciones...')
        partes.append(descarga_gbif.listar_fotos(clave, maximo_observaciones).assign(nombre_comun=comun))
    tabla = pd.concat(partes, ignore_index=True)
    tabla = tabla[~tabla['licencia'].astype(str).str.contains('-nd/', na=False)]  # decisión del 2026-12-04
    tabla = descarga_gbif.dividir_por_observacion(tabla, semilla=semilla)
    print(f'Descargando {len(tabla)} fotos (se puede cortar y retomar)...')
    tabla = descarga_gbif.descargar_fotos(tabla, carpeta / 'fotos').dropna(subset=['archivo'])
    carpeta.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(ruta_tabla, index=False)
    return tabla.reset_index(drop=True)
