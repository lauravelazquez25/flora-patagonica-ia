"""La app web (web/) usa una copia en JavaScript de la regla; sus casos de prueba los genera Python."""

import importlib.util
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('generar_casos_web', RAIZ / 'scripts' / 'generar_casos_web.py')
generador = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generador)


def test_los_casos_de_la_web_estan_al_dia_con_la_regla_de_python():
    """Si cambia nativa.respuesta, hay que regenerar los casos (y la regla en JS tiene que seguir pasando)."""
    guardados = json.loads((RAIZ / 'web' / 'pruebas' / 'casos_respuesta.json').read_text(encoding='utf-8'))
    assert guardados == json.loads(json.dumps(generador.casos_respuesta(), ensure_ascii=False)), \
        'Corré: python scripts/generar_casos_web.py'
