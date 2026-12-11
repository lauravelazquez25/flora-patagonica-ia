"""Carga de tablas de fotos (sin TensorFlow)."""

import pandas as pd

from nativa import datos


def test_cargar_tabla_aplica_las_decisiones_del_proyecto(tmp_path):
    fotos = tmp_path / 'fotos'
    (fotos / 'Notro').mkdir(parents=True)
    for n in ['a', 'b', 'c']:
        (fotos / 'Notro' / f'{n}.jpg').write_bytes(b'x')
    filas = [
        {'archivo': str(fotos / 'Notro/a.jpg'), 'nombre_comun': 'Notro', 'licencia': 'http://creativecommons.org/licenses/by/4.0/'},
        {'archivo': str(fotos / 'Notro/b.jpg'), 'nombre_comun': 'Notro', 'licencia': 'http://creativecommons.org/licenses/by-nd/4.0/'},
        {'archivo': str(fotos / 'Notro/falta.jpg'), 'nombre_comun': 'Notro', 'licencia': 'cc0'},
        {'archivo': None, 'nombre_comun': 'Notro', 'licencia': 'cc0'},
        {'archivo': str(fotos / 'Notro/c.jpg'), 'nombre_comun': 'Pino', 'licencia': 'cc0'},
    ]
    csv = tmp_path / 'fotos.csv'
    pd.DataFrame(filas).to_csv(csv, index=False)

    t = datos.cargar_tabla(csv, fotos, fotos, clases=['Calafate', 'Notro'])
    assert t['archivo'].tolist() == [str(fotos / 'Notro/a.jpg')]   # sin ND, sin faltantes, sin clases ajenas
    assert t['etiqueta'].tolist() == [1]


def test_cargar_otras_fuera_de_colab(tmp_path):
    (tmp_path / 'fotos_otras' / 'X').mkdir(parents=True)
    (tmp_path / 'fotos_otras' / 'X' / '1.jpg').write_bytes(b'x')
    pd.DataFrame([
        {'archivo': 'X/1.jpg', 'licencia': 'by', 'especie_real': 'X', 'conjunto': 'validacion'},
        {'archivo': 'X/2.jpg', 'licencia': 'by', 'especie_real': 'X', 'conjunto': 'validacion'},
    ]).to_csv(tmp_path / 'otras.csv', index=False)
    t = datos.cargar_otras(tmp_path, en_colab=False, etiqueta=15)
    assert len(t) == 1
    assert t.loc[0, 'nombre_comun'] == 'Otra planta' and t.loc[0, 'etiqueta'] == 15
