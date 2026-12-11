"""Métricas de nativa.evaluacion."""

import numpy as np
import pandas as pd
import pytest

from nativa import evaluacion
from nativa.respuesta import OTRA

CLASES = ['Calafate', 'Notro', 'Rosa mosqueta', OTRA]


def test_top_k():
    prob = np.array([[0.5, 0.3, 0.2, 0.0],
                     [0.1, 0.2, 0.3, 0.4]])
    assert evaluacion.top_k(prob, [1, 0], k=1) == 0.0
    assert evaluacion.top_k(prob, [1, 0], k=2) == 0.5
    assert evaluacion.top_k(prob, [1, 0], k=4) == 1.0


def test_exactitud_por_observacion_promedia_las_fotos_de_una_misma_planta():
    # Observación 1: una foto dudosa y una clara. Promediadas, gana la clase correcta (0).
    tabla = pd.DataFrame({'id_observacion': [1, 1, 2], 'etiqueta': [0, 0, 1]})
    prob = np.array([[0.4, 0.6, 0, 0], [0.9, 0.1, 0, 0], [0.2, 0.8, 0, 0]])
    assert (prob.argmax(1) == tabla['etiqueta']).mean() == pytest.approx(2 / 3)
    assert evaluacion.exactitud_por_observacion(tabla, prob) == 1.0


def test_falsas_alarmas_cuenta_especies_y_grupos_pero_no_dudas():
    prob = np.array([[0.9, 0.05, 0.05, 0],    # especie: falsa alarma
                     [0.4, 0.3, 0.3, 0],      # no estoy segura
                     [0.1, 0.1, 0.1, 0.7]])   # no la conozco
    assert evaluacion.falsas_alarmas(prob, CLASES, 0.65, 0.80) == pytest.approx(1 / 3)
    assert np.isnan(evaluacion.falsas_alarmas(np.empty((0, 4)), CLASES, 0.65, 0.80))


def test_alertas_falsas_lista_quien_recibio_la_alerta_equivocada():
    prob = np.array([[0.02, 0.03, 0.95, 0], [0.02, 0.03, 0.95, 0]])
    tabla = evaluacion.alertas_falsas(prob, ['Rosa mosqueta', 'Notro'], CLASES, 0.65, 0.80,
                                      ['Rosa mosqueta'], None)
    assert tabla.to_dict('records') == [{'planta real': 'Notro', 'la app dijo': 'Rosa mosqueta'}]


def test_tipos_por_especie_cada_fila_suma_uno():
    rng = np.random.default_rng(0)
    prob = rng.dirichlet(np.ones(len(CLASES)), 50)
    etiquetas = rng.integers(0, 3, 50)
    tabla = evaluacion.tipos_por_especie(prob, etiquetas, CLASES, 0.5, 0.8)
    assert list(tabla.columns) == evaluacion.TIPOS
    assert np.allclose(tabla.sum(axis=1), 1)
