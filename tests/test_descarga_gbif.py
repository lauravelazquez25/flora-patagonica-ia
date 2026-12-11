"""Descarga y división de los datos. No se conecta a internet: GBIF se simula."""

from unittest import mock

import pandas as pd
import pytest

from nativa import descarga_gbif as gbif


def tabla_falsa(n_obs=100, fotos_por_obs=3, especies=('A', 'B')):
    filas = [{'especie': e, 'id_observacion': f'{e}{o}', 'n_foto': i}
             for e in especies for o in range(n_obs) for i in range(fotos_por_obs)]
    return pd.DataFrame(filas)


def test_ninguna_observacion_queda_repartida_entre_dos_conjuntos():
    """La regla de oro contra la fuga de datos."""
    t = gbif.dividir_por_observacion(tabla_falsa())
    assert t.groupby('id_observacion')['conjunto'].nunique().max() == 1


def test_proporciones_aproximadas_por_especie():
    t = gbif.dividir_por_observacion(tabla_falsa(n_obs=200))
    obs = t.drop_duplicates('id_observacion')
    for _, grupo in obs.groupby('especie'):
        prop = grupo['conjunto'].value_counts(normalize=True)
        assert prop['validacion'] == pytest.approx(0.15, abs=0.01)
        assert prop['prueba'] == pytest.approx(0.15, abs=0.01)


def test_la_division_es_reproducible_con_la_misma_semilla():
    a = gbif.dividir_por_observacion(tabla_falsa(), semilla=42)
    b = gbif.dividir_por_observacion(tabla_falsa(), semilla=42)
    c = gbif.dividir_por_observacion(tabla_falsa(), semilla=7)
    assert a['conjunto'].equals(b['conjunto'])
    assert not a['conjunto'].equals(c['conjunto'])


def test_pide_la_foto_mediana_y_no_la_original():
    assert gbif._foto_tamano_medio('https://x/photos/1/original.jpg') == 'https://x/photos/1/medium.jpg'


def test_listar_fotos_recorre_las_paginas_y_saltea_lo_que_no_es_foto():
    class Respuesta:
        def __init__(self, datos):
            self.datos = datos

        def raise_for_status(self):
            pass

        def json(self):
            return self.datos

    def get_falso(url, params=None, timeout=None):
        inicio = params['offset']
        resultados = [{'key': inicio + i, 'species': 'Luma apiculata', 'license': 'cc-by',
                       'media': [{'type': 'StillImage', 'identifier': f'https://x/photos/{inicio + i}/original.jpg'},
                                 {'type': 'Sound', 'identifier': 'https://x/canto.mp3'}]}
                      for i in range(params['limit'])]
        return Respuesta({'results': resultados, 'endOfRecords': inicio + params['limit'] >= 450})

    with mock.patch.object(gbif.SESION, 'get', get_falso), mock.patch.object(gbif.time, 'sleep'):
        t = gbif.listar_fotos(taxon_key=1, maximo_observaciones=400)
    assert len(t) == 400                      # dos páginas (300 + 100), sin el sonido
    assert t['id_observacion'].is_unique
    assert t['url'].str.endswith('/medium.jpg').all()
