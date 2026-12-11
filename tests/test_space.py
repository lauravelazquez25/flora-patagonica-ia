"""La demo de Hugging Face (carpeta space/) se arma con plantillas que completa el notebook 10."""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _marcas_que_reemplaza_el_notebook() -> set[str]:
    nb = json.loads((RAIZ / 'notebooks' / '10_publicar.ipynb').read_text(encoding='utf-8'))
    fuente = '\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code')
    return set(re.findall(r"'(__[A-Z_]+__)':", fuente))


def test_toda_marca_de_las_plantillas_se_completa():
    marcas = set()
    for archivo in (RAIZ / 'space').iterdir():
        marcas |= set(re.findall(r'__[A-Z_]+__', archivo.read_text(encoding='utf-8')))
    marcas.discard('__name__')
    marcas.discard('__main__')
    marcas.discard('__file__')
    faltan = marcas - _marcas_que_reemplaza_el_notebook()
    assert not faltan, f'El notebook 10 no completa: {faltan}'


def test_el_space_fija_las_versiones():
    requisitos = (RAIZ / 'space' / 'requirements.txt').read_text(encoding='utf-8')
    for paquete in ['tensorflow==', 'keras==', 'nativa @ git+']:
        assert paquete in requisitos
