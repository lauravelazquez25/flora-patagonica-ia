"""Medir modelos y reglas de respuesta.

Antes, estas funciones estaban escritas dentro de los notebooks 03, 05, 07,
08 y 09, a veces repetidas con pequeñas diferencias. Acá viven una sola vez.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from nativa import respuesta
from nativa.respuesta import GRUPOS


def predecir(modelo, tabla: pd.DataFrame, tamano, verbose: int = 0) -> np.ndarray:
    """Probabilidades del modelo para cada foto de `tabla`, en el mismo orden de las filas."""
    from nativa import datos  # importa TensorFlow: solo cuando hace falta
    return modelo.predict(datos.armar_dataset(tabla, tamano=tamano), verbose=verbose)


def top_k(prob: np.ndarray, etiquetas, k: int = 3) -> float:
    """Proporción de fotos cuya especie real está entre las `k` más probables."""
    mejores = np.argsort(prob, axis=1)[:, ::-1][:, :k]
    return float(np.mean([e in fila for e, fila in zip(etiquetas, mejores, strict=True)]))


def exactitud_por_observacion(tabla: pd.DataFrame, prob: np.ndarray) -> float:
    """Exactitud promediando las probabilidades de todas las fotos de una misma observación."""
    df = pd.DataFrame(prob)
    df['id_observacion'] = tabla['id_observacion'].values
    df['etiqueta'] = tabla['etiqueta'].values
    agrupado = df.groupby('id_observacion').mean()
    pred = agrupado.drop(columns='etiqueta').values.argmax(axis=1)
    return float((pred == agrupado['etiqueta'].values).mean())


def aplicar_regla(prob: np.ndarray, clases: list[str], umbral_especie: float, umbral_grupo: float,
                  grupos: dict = GRUPOS, invasoras=(), umbral_invasora: float | None = None) -> pd.DataFrame:
    """Aplica `respuesta.responder` a muchas fotos: una fila por foto con nivel, respuesta y confianza."""
    filas = [respuesta.responder(p, clases, umbral_especie, umbral_grupo, grupos, invasoras, umbral_invasora)
             for p in prob]
    return pd.DataFrame({'nivel': [r['nivel'] for r in filas],
                         'respuesta': [r['respuesta'] for r in filas],
                         'confianza': [r['confianza'] for r in filas]})


def falsas_alarmas(prob: np.ndarray, clases: list[str], umbral_especie: float, umbral_grupo: float,
                   grupos: dict = GRUPOS, invasoras=(), umbral_invasora: float | None = None) -> float:
    """Para fotos de plantas que NO están en la lista: proporción que recibe una especie o un grupo."""
    if len(prob) == 0:
        return float('nan')
    niveles = aplicar_regla(prob, clases, umbral_especie, umbral_grupo, grupos, invasoras, umbral_invasora)['nivel']
    return float(niveles.isin(['especie', 'grupo']).mean())


def alertas_falsas(prob: np.ndarray, reales, clases: list[str], umbral_especie: float, umbral_grupo: float,
                   invasoras, umbral_invasora: float | None, grupos: dict = GRUPOS) -> pd.DataFrame:
    """Fotos que recibieron una alerta de invasora que no correspondía: qué planta era y qué dijo la app."""
    filas = []
    for p, real in zip(prob, reales, strict=True):
        r = respuesta.responder(p, clases, umbral_especie, umbral_grupo, grupos, invasoras, umbral_invasora)
        if r['nivel'] == 'especie' and r['respuesta'] in invasoras and r['respuesta'] != real:
            filas.append({'planta real': real, 'la app dijo': r['respuesta']})
    return pd.DataFrame(filas, columns=['planta real', 'la app dijo'])


TIPOS = ['especie correcta', 'grupo correcto', 'no estoy segura', 'grupo incorrecto', 'especie incorrecta']


def tipos_por_especie(prob: np.ndarray, etiquetas, clases: list[str], umbral_especie: float,
                      umbral_grupo: float, grupos: dict = GRUPOS) -> pd.DataFrame:
    """Para cada especie real, qué proporción de sus fotos recibe cada tipo de respuesta (ver `TIPOS`).

    "No la conozco" se cuenta junto con "no estoy segura": las dos son respuestas que no nombran nada.
    """
    filas = []
    for p, e in zip(prob, etiquetas, strict=True):
        real = clases[int(e)]
        r = respuesta.responder(p, clases, umbral_especie, umbral_grupo, grupos)
        if r['nivel'] == 'especie':
            tipo = 'especie correcta' if r['respuesta'] == real else 'especie incorrecta'
        elif r['nivel'] == 'grupo':
            tipo = 'grupo correcto' if real in r['miembros'] else 'grupo incorrecto'
        else:
            tipo = 'no estoy segura'
        filas.append({'especie': real, 'tipo': tipo})
    tabla = pd.DataFrame(filas)
    return pd.crosstab(tabla['especie'], tabla['tipo'], normalize='index').reindex(columns=TIPOS, fill_value=0)
