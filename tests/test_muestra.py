"""Muestra de los cuadernos de estudio. No se conecta a internet: GBIF se simula."""

from unittest import mock

import pandas as pd

from nativa import muestra


def _listar_falso(clave, maximo):
    return pd.DataFrame([{'especie': f'sp{clave}', 'id_observacion': f'{clave}-{o}', 'n_foto': 0,
                          'url': 'u', 'licencia': lic}
                         for o, lic in enumerate(['http://cc/by/4.0/', 'http://cc/by-nc-nd/4.0/'] * 5)])


def _descargar_falso(tabla, carpeta):
    rutas = []
    for fila in tabla.itertuples():
        ruta = carpeta / f'{fila.id_observacion}.jpg'
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_bytes(b'x')
        rutas.append(str(ruta))
    return tabla.assign(archivo=rutas)


def test_baja_saca_nd_y_reutiliza(tmp_path):
    especies = {'Uno': 'Genero uno', 'Dos': 'Genero dos'}
    with mock.patch.object(muestra.descarga_gbif, 'buscar_especie', side_effect=[{'taxon_key': 1}, {'taxon_key': 2}]), \
         mock.patch.object(muestra.descarga_gbif, 'listar_fotos', side_effect=_listar_falso), \
         mock.patch.object(muestra.descarga_gbif, 'descargar_fotos', side_effect=_descargar_falso):
        tabla = muestra.bajar_muestra(tmp_path, especies)
    assert set(tabla['nombre_comun']) == {'Uno', 'Dos'}
    assert not tabla['licencia'].str.contains('-nd/').any()
    assert set(tabla['conjunto']) <= {'entrenamiento', 'validacion', 'prueba'}

    # Segunda vez: no vuelve a consultar GBIF.
    with mock.patch.object(muestra.descarga_gbif, 'buscar_especie', side_effect=AssertionError('no debía bajar')):
        otra_vez = muestra.bajar_muestra(tmp_path, {'Uno': 'Genero uno'})
    assert set(otra_vez['nombre_comun']) == {'Uno'}
