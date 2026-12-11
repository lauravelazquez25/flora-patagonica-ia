"""Prototipo web de la app: subís una foto y te dice qué planta es.

Usa exactamente lo que medimos en los notebooks:
- el modelo y la configuración guardados por los notebooks (`config_app.json`),
- la regla de respuesta de `src/nativa/respuesta.py` (especie, género o "no estoy segura").

Cómo correrlo:
- En Colab: notebook `06_prototipo.ipynb`.
- En una computadora:  python app/app.py --modelos RUTA/A/modelos [--compartir]
- En Hugging Face Spaces: el notebook `10_publicar.ipynb` copia este archivo al Space
  (como `prototipo.py`) junto con `space/app.py`, que baja el modelo del Hub.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
try:
    from nativa import respuesta
except ImportError:  # sin instalar el paquete (pip install -e .), lo buscamos en src/
    sys.path.append(str(RAIZ / 'src'))
    from nativa import respuesta


def aviso(config: dict) -> str:
    """Advertencia con el error real medido en el conjunto de prueba (notebook 05)."""
    acierto = config.get('resultados_prueba', {}).get('acierto especie')
    error = (f"En las pruebas, se equivocó en el {100 * (1 - acierto):.0f} % de las veces que "
             "nombró una especie, y a veces se equivoca *muy segura*. ") if acierto else ''
    return ("⚠️ **Es una ayuda, no un veredicto.** " + error +
            "Ante la duda, mirá la hoja y la flor de cerca, o consultá a alguien que sepa.")


def cargar_config(carpeta_modelos: Path) -> dict:
    return json.loads((Path(carpeta_modelos) / 'config_app.json').read_text(encoding='utf-8'))


def cargar_especies(ruta_csv: Path = RAIZ / 'data' / 'especies.csv') -> dict:
    """Nombre común → {nombre_cientifico, ambiente, estatus}."""
    tabla = pd.read_csv(ruta_csv)
    return tabla.set_index('nombre_comun').to_dict(orient='index')


def preparar_imagen(imagen: Image.Image, tamano) -> np.ndarray:
    """Igual que `datos.leer_foto`: RGB, redimensionado a `tamano`, valores 0–255.

    El modelo trae su propio preprocesamiento (include_preprocessing=True),
    así que NO hay que normalizar acá. Si cambiáramos esto, la app vería las
    fotos distinto de como las vio el modelo al entrenar.
    """
    import tensorflow as tf
    imagen = ImageOps.exif_transpose(imagen).convert('RGB')  # fotos de celular giradas
    arr = np.asarray(imagen, dtype=np.float32)
    arr = tf.image.resize(arr, tamano).numpy()
    return arr[np.newaxis, ...]


class Clasificador:
    def __init__(self, carpeta_modelos: Path, ruta_especies: Path | None = None):
        import keras
        self.config = cargar_config(carpeta_modelos)
        self.modelo = keras.models.load_model(Path(carpeta_modelos) / self.config['modelo'])
        self.especies = cargar_especies(ruta_especies) if ruta_especies else cargar_especies()

    def predecir(self, imagen: Image.Image) -> tuple[dict, dict]:
        """Devuelve (respuesta de la regla, probabilidades por clase)."""
        c = self.config
        prob = self.modelo.predict(preparar_imagen(imagen, c['tamano']), verbose=0)[0]
        r = respuesta.responder(prob, c['clases'], c['umbral_especie'], c['umbral_grupo'], c['grupos'],
                               c.get('invasoras', ()), c.get('umbral_invasora'))
        return r, {clase: float(p) for clase, p in zip(c['clases'], prob, strict=True)}

    def ficha(self, nombre: str) -> str:
        datos = self.especies.get(nombre, {})
        if not datos:
            return ''
        texto = f"*{datos['nombre_cientifico']}* · {datos['ambiente']}"
        if datos['estatus'] == 'invasora':
            texto += ("\n\n🚩 **Especie exótica invasora.** Antes de arrancarla o reportarla, "
                      "confirmá la identificación: confundir una nativa sería peor que no hacer nada.")
        return texto

    def texto_respuesta(self, r: dict) -> str:
        if r['nivel'] == 'especie':
            return f"## 🌿 {r['respuesta']}\n\n{self.ficha(r['respuesta'])}"
        if r['nivel'] == 'grupo':
            miembros = ', '.join(r['miembros'])
            return (f"## 🌳 Es un {r['respuesta'].split(' (')[0]}\n\n"
                    f"Probablemente {miembros}, pero con esta foto no puedo distinguir cuál. "
                    "Una foto de cerca de la hoja ayudaría.")
        if r['nivel'] == 'otra':
            return ("## 🔎 No la conozco\n\nParece una planta que no está entre las que aprendí. "
                    "Puede ser otra especie, o una foto muy distinta de las que vi al entrenar.")
        return ("## 🤔 No estoy segura\n\nAbajo están las tres opciones más probables. "
                "Probá con otra foto: más cerca, con buena luz y mostrando hoja o flor.")


def armar_interfaz(clasificador: Clasificador):
    import gradio as gr

    def analizar(imagen):
        if imagen is None:
            return 'Subí una foto para empezar.', {}
        r, probs = clasificador.predecir(imagen)
        return clasificador.texto_respuesta(r), probs

    especies = [c for c in clasificador.config['clases'] if c != respuesta.OTRA]
    nombres = ', '.join(especies)
    if respuesta.OTRA in clasificador.config['clases']:
        nota = "Si tu planta no está en la lista, intento decirte que no la conozco, aunque a veces me equivoco."
    else:
        nota = "Si tu planta no está en la lista, igual va a contestar alguna de estas, así que tomalo con cuidado."
    with gr.Blocks(title='Nativa · flora patagónica') as demo:
        gr.Markdown(
            "# 🌱 Nativa · ¿qué planta es?\n"
            "Prototipo para reconocer flora del bosque andino y la estepa patagónica.\n\n"
            f"Conoce **{len(especies)} especies**: {nombres}. " + nota
        )
        with gr.Row():
            with gr.Column():
                foto = gr.Image(type='pil', label='Tu foto', sources=['upload', 'webcam'])
                boton = gr.Button('Identificar', variant='primary')
            with gr.Column():
                salida = gr.Markdown()
                probabilidades = gr.Label(num_top_classes=3, label='Las 3 más probables')
        gr.Markdown(aviso(clasificador.config))
        boton.click(analizar, inputs=foto, outputs=[salida, probabilidades])
        foto.upload(analizar, inputs=foto, outputs=[salida, probabilidades])
    return demo


if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Prototipo web de flora patagónica')
    p.add_argument('--modelos', required=True, help='Carpeta con config_app.json y el modelo .keras')
    p.add_argument('--compartir', action='store_true', help='Crea un enlace público temporal (72 h)')
    args = p.parse_args()
    armar_interfaz(Clasificador(Path(args.modelos))).launch(share=args.compartir)
