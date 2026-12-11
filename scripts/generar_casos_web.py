"""Genera los casos con los que se prueba la versión JavaScript de la app (web/).

    python scripts/generar_casos_web.py            # casos de la regla de respuesta
    python scripts/generar_casos_web.py --imagen   # casos de redimensionado (necesita TensorFlow)

Los resultados los calcula el código de Python (`nativa.respuesta` y
`tf.image.resize`), y los tests de `web/pruebas/` exigen que JavaScript dé lo mismo.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from nativa import respuesta

RAIZ = Path(__file__).resolve().parent.parent
CARPETA = RAIZ / 'web' / 'pruebas'
UMBRALES = {'umbral_especie': 0.65, 'umbral_grupo': 0.85, 'umbral_invasora': 0.86}


def casos_respuesta(n: int = 300, semilla: int = 0) -> dict:
    especies = pd.read_csv(RAIZ / 'data' / 'especies.csv')
    clases = list(especies['nombre_comun']) + [respuesta.OTRA]
    invasoras = list(especies.loc[especies['estatus'] == 'invasora', 'nombre_comun'])
    rng = np.random.default_rng(semilla)
    casos = []
    for i in range(n):
        # Mezcla de fotos "fáciles" (una clase domina) y "difíciles" (repartidas)
        alfa = np.full(len(clases), 0.3)
        alfa[rng.integers(len(clases))] = rng.choice([0.5, 3.0, 8.0])
        if i % 4 == 0:  # repartir entre un grupo, para que aparezcan respuestas de género
            alfa[:] = 0.05
            for m in list(respuesta.GRUPOS.values())[(i // 4) % 2]:
                alfa[clases.index(m)] = 3.0
        prob = rng.dirichlet(alfa).astype(np.float32)
        r = respuesta.responder(prob, clases, UMBRALES['umbral_especie'], UMBRALES['umbral_grupo'],
                                respuesta.GRUPOS, invasoras, UMBRALES['umbral_invasora'])
        casos.append({'prob': [float(p) for p in prob], 'esperado': {
            'nivel': r['nivel'], 'respuesta': r['respuesta'],
            'posible_invasora': bool(r.get('posible_invasora', False)),
            'top3': [nombre for nombre, _ in r['top3']]}})
    niveles = pd.Series([c['esperado']['nivel'] for c in casos]).value_counts().to_dict()
    alertas = sum(c['esperado']['posible_invasora'] for c in casos)
    print('Casos por nivel:', niveles, '· posibles invasoras:', alertas)
    assert set(niveles) == {'especie', 'grupo', 'no_se', 'otra'} and alertas > 0, 'Faltan caminos de la regla'
    return {'clases': clases, 'grupos': respuesta.GRUPOS, 'invasoras': invasoras, **UMBRALES, 'casos': casos}


def casos_imagen(semilla: int = 0) -> dict:
    import tensorflow as tf
    rng = np.random.default_rng(semilla)
    casos = []
    tamanos = [((5, 7), (3, 4)), ((5, 7), (11, 9)), ((40, 31), (12, 12)), ((8, 8), (8, 8))]
    for (alto_in, ancho_in), (alto, ancho) in tamanos:
        rgb = rng.integers(0, 256, (alto_in, ancho_in, 3)).astype(np.float32)
        salida = tf.image.resize(rgb, (alto, ancho)).numpy()
        rgba = np.concatenate([rgb, np.full((alto_in, ancho_in, 1), 255.0)], axis=-1)
        casos.append({'alto_entrada': alto_in, 'ancho_entrada': ancho_in, 'alto': alto, 'ancho': ancho,
                      'rgba': rgba.astype(int).ravel().tolist(),
                      'esperado': [round(float(v), 4) for v in salida.ravel()]})
    return {'casos': casos}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--imagen', action='store_true', help='generar los casos de redimensionado (usa TensorFlow)')
    args = p.parse_args()
    if args.imagen:
        destino, datos = CARPETA / 'casos_imagen.json', casos_imagen()
    else:
        destino, datos = CARPETA / 'casos_respuesta.json', casos_respuesta()
    destino.write_text(json.dumps(datos, ensure_ascii=False) + '\n', encoding='utf-8')
    print('Guardado en', destino.relative_to(RAIZ))
