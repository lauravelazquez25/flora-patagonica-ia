"""La regla de respuesta: lo que la app le dice a la persona.

Cada test arma un vector de probabilidades a mano y comprueba que la
regla responda lo que dice su documentación.
"""

import numpy as np
import pytest

from nativa import respuesta
from nativa.respuesta import OTRA, responder

CLASES = ['Calafate', 'Michay', 'Lenga', 'Ñire', 'Coihue', 'Notro', 'Rosa mosqueta', OTRA]


def prob(**valores):
    """Vector de probabilidades: lo no nombrado se reparte en partes iguales."""
    p = np.zeros(len(CLASES))
    for nombre, v in valores.items():
        p[CLASES.index(nombre.replace('_', ' '))] = v
    resto = [i for i in range(len(CLASES)) if p[i] == 0]
    p[resto] = (1 - p.sum()) / len(resto)
    return p


def test_nombra_la_especie_si_supera_el_umbral():
    r = responder(prob(Notro=0.9), CLASES, 0.65, 0.80)
    assert r['nivel'] == 'especie'
    assert r['respuesta'] == 'Notro'
    assert r['confianza'] == pytest.approx(0.9)


def test_nombra_el_grupo_cuando_la_especie_no_alcanza_pero_el_genero_si():
    r = responder(prob(Lenga=0.5, Ñire=0.4, Coihue=0.02), CLASES, 0.65, 0.80)
    assert r['nivel'] == 'grupo'
    assert r['respuesta'].startswith('Nothofagus')
    assert r['confianza'] == pytest.approx(0.92)   # suma de lenga + ñire + coihue


def test_no_estoy_segura_muestra_las_tres_mas_probables_en_orden():
    r = responder(prob(Notro=0.4, Calafate=0.3, Coihue=0.2), CLASES, 0.65, 0.80)
    assert r['nivel'] == 'no_se'
    assert [c for c, _ in r['top3']] == ['Notro', 'Calafate', 'Coihue']


def test_otra_planta_responde_no_la_conozco_aunque_tenga_poca_confianza():
    r = responder(prob(Otra_planta=0.3, Notro=0.25), CLASES, 0.65, 0.80)
    assert r['nivel'] == 'otra'
    assert r['respuesta'] == 'No la conozco'


def test_invasora_con_umbral_propio_exige_mas_confianza():
    p = prob(Rosa_mosqueta=0.8)
    assert responder(p, CLASES, 0.65, 0.80)['nivel'] == 'especie'
    r = responder(p, CLASES, 0.65, 0.80, invasoras=['Rosa mosqueta'], umbral_invasora=0.86)
    assert r['nivel'] == 'no_se'
    assert r['posible_invasora'] is True
    assert responder(prob(Rosa_mosqueta=0.9), CLASES, 0.65, 0.80,
                     invasoras=['Rosa mosqueta'], umbral_invasora=0.86)['nivel'] == 'especie'


def test_el_umbral_de_invasora_no_afecta_a_las_nativas():
    r = responder(prob(Notro=0.8), CLASES, 0.65, 0.80, invasoras=['Rosa mosqueta'], umbral_invasora=0.99)
    assert r['nivel'] == 'especie'


def test_evaluar_regla_cuenta_bien_y_las_proporciones_suman_uno():
    etiquetas = [CLASES.index('Notro'), CLASES.index('Notro'), CLASES.index('Lenga'), CLASES.index('Calafate')]
    probs = np.array([
        prob(Notro=0.9),             # especie correcta
        prob(Calafate=0.9),          # especie incorrecta
        prob(Lenga=0.5, Ñire=0.4),   # grupo correcto
        prob(Notro=0.4),             # no estoy segura
    ])
    r = respuesta.evaluar_regla(probs, etiquetas, CLASES, 0.65, 0.80)
    assert r['responde especie'] == 0.5
    assert r['acierto especie'] == 0.5
    assert r['acierto grupo'] == 1.0
    assert r['respuestas útiles y correctas'] == 0.5
    total = r['responde especie'] + r['responde grupo'] + r['no estoy segura'] + r['no la conozco']
    assert total == pytest.approx(1.0)


def test_alerta_invasora_precision_y_deteccion():
    probs = np.array([prob(Rosa_mosqueta=0.95), prob(Rosa_mosqueta=0.95), prob(Rosa_mosqueta=0.5)])
    reales = ['Rosa mosqueta', 'Notro', 'Rosa mosqueta']
    r = respuesta.evaluar_alerta_invasora(probs, reales, CLASES, 0.65, 0.80, ['Rosa mosqueta'], 0.86)
    assert r['alertas'] == 2
    assert r['alertas falsas'] == 1
    assert r['precisión alerta'] == 0.5
    assert r['detección invasoras'] == 0.5
