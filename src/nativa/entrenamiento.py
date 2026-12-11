"""Construcción y entrenamiento del clasificador, en dos etapas.

Es la misma receta del notebook 02 (que la explica paso a paso), empaquetada
en funciones para poder repetirla con distintas configuraciones sin copiar
código. Si cambiás algo acá, cambia para todos los experimentos por igual:
eso es justamente lo que queremos para compararlos de forma justa.
"""

from __future__ import annotations

import keras
import pandas as pd
from keras import layers


def construir_modelo(n_clases: int, tamano=(224, 224), pesos='imagenet'):
    aumento = keras.Sequential([
        layers.RandomFlip('horizontal'),
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.15),
        layers.RandomContrast(0.2),
    ], name='aumento_de_datos')
    base = keras.applications.EfficientNetV2B0(
        include_top=False, weights=pesos, input_shape=tuple(tamano) + (3,),
        include_preprocessing=True)
    base.trainable = False
    entradas = keras.Input(shape=tuple(tamano) + (3,))
    x = aumento(entradas)
    x = base(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.2)(x)
    salidas = layers.Dense(n_clases, activation='softmax')(x)
    return keras.Model(entradas, salidas), base


def pesos_por_clase(etiquetas: pd.Series) -> dict:
    conteo = etiquetas.value_counts().sort_index()
    return {int(i): float(conteo.sum() / (len(conteo) * n)) for i, n in conteo.items()}


def _compilar(modelo, tasa):
    modelo.compile(
        optimizer=keras.optimizers.Adam(tasa),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy', keras.metrics.SparseTopKCategoricalAccuracy(k=3, name='top3')],
    )


def entrenar_dos_etapas(modelo, base, ds_entrenamiento, ds_validacion, pesos_clase,
                        epocas=15, capas_finas=40):
    """Etapa A: solo la capa nueva. Etapa B: ajuste fino de las últimas capas."""
    parada = keras.callbacks.EarlyStopping(monitor='val_loss', patience=3, restore_best_weights=True)

    _compilar(modelo, 1e-3)
    h1 = modelo.fit(ds_entrenamiento, validation_data=ds_validacion, epochs=epocas,
                    class_weight=pesos_clase, callbacks=[parada])

    base.trainable = True
    for capa in base.layers[:-capas_finas]:
        capa.trainable = False
    for capa in base.layers:
        if isinstance(capa, layers.BatchNormalization):
            capa.trainable = False
    _compilar(modelo, 1e-5)
    h2 = modelo.fit(ds_entrenamiento, validation_data=ds_validacion, epochs=epocas,
                    class_weight=pesos_clase, callbacks=[parada])
    return [h1, h2]
