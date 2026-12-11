"""Funciones para preparar las fotos y armar los datasets de TensorFlow.

Las usa notebooks/03_evaluacion.ipynb (y las que vengan). Reúnen lo que el
notebook 02 hace paso a paso, para no repetir código.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pandas as pd

TAMANO = (224, 224)
LOTE = 32


def preparar_fotos_locales(carpeta_proyecto: Path, en_colab: bool) -> tuple[Path, Path]:
    """Deja las fotos en el disco local de Colab (ver notebook 02, sección 0b).

    Devuelve (carpeta_en_drive, carpeta_local). Fuera de Colab, las dos son
    la misma carpeta y no se copia nada.
    """
    fotos_drive = Path(carpeta_proyecto) / 'fotos'
    if not en_colab:
        return fotos_drive, fotos_drive
    fotos_local = Path('/content/fotos')
    zip_drive = Path(carpeta_proyecto) / 'fotos.zip'
    if not fotos_local.exists():
        if not zip_drive.exists():
            print('Armando fotos.zip desde Drive (solo la primera vez, tarda)...')
            subprocess.run(['zip', '-rq0', '/content/fotos.zip', 'fotos'], cwd=carpeta_proyecto, check=True)
            shutil.copy('/content/fotos.zip', zip_drive)
        else:
            print('Copiando fotos.zip desde Drive...')
            shutil.copy(zip_drive, '/content/fotos.zip')
        subprocess.run(['unzip', '-q', '/content/fotos.zip', '-d', '/content'], check=True)
        Path('/content/fotos.zip').unlink()
    return fotos_drive, fotos_local


def cargar_tabla(ruta_csv: Path, fotos_drive: Path, fotos_local: Path, clases: list[str]) -> pd.DataFrame:
    """Lee fotos.csv y aplica las decisiones del proyecto.

    - Solo fotos descargadas y presentes en disco.
    - Rutas apuntando al disco local.
    - Sin fotos con licencia ND (decisión del 2026-12-04).
    - Etiqueta numérica según la lista de clases GUARDADA con el modelo.
    """
    fotos = pd.read_csv(ruta_csv).dropna(subset=['archivo'])
    fotos['archivo'] = fotos['archivo'].str.replace(str(fotos_drive), str(fotos_local), regex=False)
    fotos = fotos[fotos['archivo'].map(lambda p: Path(p).exists())]
    if 'licencia' in fotos:
        fotos = fotos[~fotos['licencia'].str.contains('-nd/', na=False)]
    indice = {nombre: i for i, nombre in enumerate(clases)}
    fotos = fotos[fotos['nombre_comun'].isin(indice)].copy()
    fotos['etiqueta'] = fotos['nombre_comun'].map(indice)
    return fotos.reset_index(drop=True)


def leer_foto(ruta, etiqueta=0, tamano=TAMANO):
    import tensorflow as tf
    datos = tf.io.read_file(ruta)
    img = tf.io.decode_image(datos, channels=3, expand_animations=False)
    img = tf.image.resize(img, tamano)
    return img, etiqueta


def armar_dataset(tabla: pd.DataFrame, mezclar: bool = False, tamano=TAMANO):
    """Dataset de TensorFlow por lotes. Sin mezclar, respeta el orden de la tabla
    (importante para emparejar predicciones con filas)."""
    import tensorflow as tf
    ds = tf.data.Dataset.from_tensor_slices((tabla['archivo'].values, tabla['etiqueta'].values))
    if mezclar:
        ds = ds.shuffle(len(tabla), seed=42)
    return (ds.map(lambda r, e: leer_foto(r, e, tamano), num_parallel_calls=tf.data.AUTOTUNE)
              .batch(LOTE).prefetch(tf.data.AUTOTUNE))


def cargar_otras(carpeta_proyecto: Path, en_colab: bool, etiqueta: int, nombre: str = 'Otra planta') -> pd.DataFrame:
    """Fotos de "otra planta" que bajó el notebook 08 (otras.csv + fotos_otras.zip).

    En Colab descomprime el zip al disco local la primera vez. Saca las ND y
    deja `nombre_comun` y `etiqueta` de la clase "otra planta"; la especie
    verdadera queda en `especie_real`.
    """
    carpeta_proyecto = Path(carpeta_proyecto)
    carpeta = Path('/content/fotos_otras') if en_colab else carpeta_proyecto / 'fotos_otras'
    zip_drive = carpeta_proyecto / 'fotos_otras.zip'
    if en_colab and not carpeta.exists():
        print('Copiando fotos_otras.zip desde Drive...')
        shutil.copy(zip_drive, '/content/fotos_otras.zip')
        subprocess.run(['unzip', '-q', '/content/fotos_otras.zip', '-d', '/content'], check=True)
        Path('/content/fotos_otras.zip').unlink()
    otras = pd.read_csv(carpeta_proyecto / 'otras.csv').dropna(subset=['archivo'])
    otras['archivo'] = otras['archivo'].map(lambda p: str(carpeta / p))
    otras = otras[otras['archivo'].map(lambda p: Path(p).exists())]
    otras = otras[~otras['licencia'].astype(str).str.contains('-nd/', na=False)]
    return otras.assign(nombre_comun=nombre, etiqueta=etiqueta).reset_index(drop=True)
