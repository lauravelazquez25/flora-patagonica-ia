"""Demo pública de Nativa en Hugging Face Spaces.

Este archivo es solo el "enchufe": baja el modelo publicado en el Hub y usa la
misma interfaz y la misma regla de respuesta que el prototipo (`app/app.py`,
que el notebook 10 copia acá como `prototipo.py`).
"""

import os
from pathlib import Path

import prototipo
from huggingface_hub import snapshot_download

REPO_MODELO = os.environ.get('REPO_MODELO', 'lauvelazquez/nativa-flora-patagonica')
AQUI = Path(__file__).resolve().parent

carpeta_modelo = Path(snapshot_download(REPO_MODELO))
clasificador = prototipo.Clasificador(carpeta_modelo, ruta_especies=AQUI / 'especies.csv')
demo = prototipo.armar_interfaz(clasificador)

if __name__ == '__main__':
    demo.launch()
