"""Conversión a LiteRT. Necesita TensorFlow: en GitHub (sin TensorFlow) estos tests se saltean."""

import numpy as np
import pandas as pd
import pytest

tf = pytest.importorskip('tensorflow')
keras = pytest.importorskip('keras')

from nativa import exportar  # noqa: E402


@pytest.fixture(scope='module')
def modelo_chico():
    keras.utils.set_random_seed(0)
    # Como el modelo real, recibe valores 0–255 y trae su propio preprocesamiento (Rescaling).
    return keras.Sequential([keras.Input((8, 8, 3)), keras.layers.Rescaling(1 / 255), keras.layers.Conv2D(4, 3),
                             keras.layers.GlobalAveragePooling2D(), keras.layers.Dense(3, activation='softmax')])


@pytest.fixture(scope='module')
def fotos(tmp_path_factory):
    carpeta = tmp_path_factory.mktemp('fotos')
    rng = np.random.default_rng(0)
    rutas = []
    for i in range(4):
        ruta = carpeta / f'{i}.png'
        tf.io.write_file(str(ruta), tf.io.encode_png(rng.integers(0, 256, (12, 10, 3)).astype(np.uint8)))
        rutas.append(str(ruta))
    return pd.DataFrame({'archivo': rutas})


@pytest.mark.parametrize('float16', [False, True])
def test_el_modelo_convertido_responde_igual(modelo_chico, fotos, float16):
    from nativa import evaluacion
    tflite = exportar.convertir_a_tflite(modelo_chico, (8, 8), float16=float16)
    esperado = evaluacion.predecir(modelo_chico, fotos.assign(etiqueta=0), (8, 8))
    obtenido = exportar.predecir_tflite(tflite, fotos, (8, 8))
    assert obtenido.shape == esperado.shape
    assert np.abs(obtenido - esperado).max() < (1e-2 if float16 else 1e-5)


def test_la_entrada_es_de_una_foto_por_vez(modelo_chico):
    """LiteRT.js no acepta dimensiones variables (tampoco el lote)."""
    interprete = exportar._interprete(exportar.convertir_a_tflite(modelo_chico, (8, 8)))
    assert list(interprete.get_input_details()[0]['shape']) == [1, 8, 8, 3]
