"""Convertir el modelo a LiteRT (.tflite) para que corra en el navegador y en el celular.

Lo usa el notebook 11. LiteRT es el nuevo nombre de TensorFlow Lite.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def convertir_a_tflite(modelo, tamano, float16: bool = False) -> bytes:
    """Convierte un modelo de Keras a LiteRT con entrada FIJA [1, alto, ancho, 3].

    LiteRT.js (navegador) no acepta dimensiones variables, ni siquiera el
    tamaño del lote: por eso la entrada es de a una foto.

    Con `float16=True` los pesos se guardan en 16 bits: el archivo pesa la
    mitad y las cuentas se siguen haciendo en 32 bits. Hay que comprobar que
    responda igual (notebook 11).
    """
    import tensorflow as tf

    alto, ancho = tamano

    @tf.function(input_signature=[tf.TensorSpec([1, alto, ancho, 3], tf.float32, name='foto')])
    def servir(foto):
        return modelo(foto, training=False)

    conversor = tf.lite.TFLiteConverter.from_concrete_functions([servir.get_concrete_function()])
    if float16:
        conversor.optimizations = [tf.lite.Optimize.DEFAULT]
        conversor.target_spec.supported_types = [tf.float16]
    return conversor.convert()


def _interprete(ruta_o_bytes):
    try:
        from ai_edge_litert.interpreter import Interpreter
    except ImportError:  # versiones de TensorFlow que todavía lo traen
        import tensorflow as tf
        Interpreter = tf.lite.Interpreter
    if isinstance(ruta_o_bytes, (bytes, bytearray)):
        contenido = bytes(ruta_o_bytes)
        interprete = Interpreter(model_content=contenido)
        interprete._contenido = contenido  # el intérprete no guarda los bytes: si se liberan, lee basura
        return interprete
    return Interpreter(model_path=str(ruta_o_bytes))


def predecir_tflite(modelo_tflite, tabla: pd.DataFrame, tamano) -> np.ndarray:
    """Probabilidades del modelo LiteRT para cada foto de `tabla`, leídas igual que en el entrenamiento."""
    from nativa import datos

    interprete = _interprete(modelo_tflite)
    interprete.allocate_tensors()
    entrada = interprete.get_input_details()[0]['index']
    salida = interprete.get_output_details()[0]['index']
    resultados = []
    for ruta in tabla['archivo']:
        foto, _ = datos.leer_foto(ruta, 0, tamano)
        interprete.set_tensor(entrada, foto.numpy()[np.newaxis].astype(np.float32))
        interprete.invoke()
        resultados.append(interprete.get_tensor(salida)[0].copy())
    return np.stack(resultados)
