"""Reglas del repositorio que no son código, pero que importan."""

import json
from pathlib import Path

import pandas as pd
import pytest

from nativa.respuesta import GRUPOS

RAIZ = Path(__file__).resolve().parent.parent
NOTEBOOKS = sorted((RAIZ / 'notebooks').rglob('*.ipynb'))  # incluye notebooks/estudio/


@pytest.mark.parametrize('notebook', NOTEBOOKS, ids=lambda p: p.name)
def test_los_notebooks_se_suben_sin_salidas(notebook):
    """Las salidas pueden incluir fotos de terceros (con licencia) y pesan mucho."""
    nb = json.loads(notebook.read_text(encoding='utf-8'))
    con_salidas = [i for i, c in enumerate(nb['cells']) if c.get('outputs')]
    assert not con_salidas, f'Celdas con salidas: {con_salidas}. En Colab: Editar → Borrar todas las salidas.'


def test_lista_de_especies():
    especies = pd.read_csv(RAIZ / 'data' / 'especies.csv')
    assert len(especies) == 15
    assert especies['nombre_comun'].is_unique
    assert set(especies['estatus']) == {'nativa', 'invasora'}
    nombres = set(especies['nombre_comun'])
    for miembros in GRUPOS.values():
        assert set(miembros) <= nombres
