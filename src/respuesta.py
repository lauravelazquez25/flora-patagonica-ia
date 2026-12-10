"""Regla de respuesta de la app: especie, género o "no estoy segura".

Es la misma lógica que va a usar la aplicación. Por eso vive en src/ y no
solo en un notebook: así lo que medimos es exactamente lo que la app hace.
"""

from __future__ import annotations

import numpy as np

# Grupos por género botánico: especies que el modelo confunde entre sí
# y que una persona también podría confundir con una sola foto.
GRUPOS = {
    'Nothofagus (lenga, ñire o coihue)': ['Lenga', 'Ñire', 'Coihue'],
    'Berberis (calafate o michay)': ['Calafate', 'Michay'],
}


def responder(prob: np.ndarray, clases: list[str], umbral_especie: float,
              umbral_grupo: float, grupos: dict = GRUPOS) -> dict:
    """Decide qué responderle a la persona para UNA foto.

    1. Si la especie más probable supera `umbral_especie` → nombra la especie.
    2. Si no, pero la especie más probable pertenece a un grupo y la suma de
       las probabilidades de ese grupo supera `umbral_grupo` → nombra el grupo.
    3. Si tampoco → "no estoy segura" y muestra las 3 más probables.
    """
    orden = np.argsort(prob)[::-1]
    mejor = clases[orden[0]]
    top3 = [(clases[i], float(prob[i])) for i in orden[:3]]

    if prob[orden[0]] >= umbral_especie:
        return {'nivel': 'especie', 'respuesta': mejor, 'confianza': float(prob[orden[0]]), 'top3': top3}

    for nombre_grupo, miembros in grupos.items():
        if mejor in miembros:
            p_grupo = float(sum(prob[clases.index(m)] for m in miembros if m in clases))
            if p_grupo >= umbral_grupo:
                return {'nivel': 'grupo', 'respuesta': nombre_grupo, 'confianza': p_grupo,
                        'miembros': miembros, 'top3': top3}

    return {'nivel': 'no_se', 'respuesta': 'No estoy segura', 'confianza': float(prob[orden[0]]), 'top3': top3}


def evaluar_regla(prob: np.ndarray, etiquetas, clases: list[str], umbral_especie: float,
                  umbral_grupo: float, grupos: dict = GRUPOS) -> dict:
    """Aplica la regla a muchas fotos y resume qué tan bien responde.

    Una respuesta de grupo es "correcta" si la especie real está en el grupo.
    """
    n = {'especie': 0, 'grupo': 0, 'no_se': 0}
    aciertos = {'especie': 0, 'grupo': 0}
    top3_no_se = 0
    for p, e in zip(prob, etiquetas):
        r = responder(p, clases, umbral_especie, umbral_grupo, grupos)
        real = clases[int(e)]
        n[r['nivel']] += 1
        if r['nivel'] == 'especie':
            aciertos['especie'] += r['respuesta'] == real
        elif r['nivel'] == 'grupo':
            aciertos['grupo'] += real in r['miembros']
        else:
            top3_no_se += real in [c for c, _ in r['top3']]
    total = len(etiquetas)
    return {
        'responde especie': n['especie'] / total,
        'responde grupo': n['grupo'] / total,
        'no estoy segura': n['no_se'] / total,
        'acierto especie': aciertos['especie'] / n['especie'] if n['especie'] else float('nan'),
        'acierto grupo': aciertos['grupo'] / n['grupo'] if n['grupo'] else float('nan'),
        'top-3 cuando duda': top3_no_se / n['no_se'] if n['no_se'] else float('nan'),
        'respuestas útiles y correctas': (aciertos['especie'] + aciertos['grupo']) / total,
    }
