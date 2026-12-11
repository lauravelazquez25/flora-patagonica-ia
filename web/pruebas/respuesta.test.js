// La regla en JavaScript tiene que responder EXACTAMENTE lo mismo que la de Python.
// Correr con:  node --test web/
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';

import { responder } from '../respuesta.js';

const datos = JSON.parse(readFileSync(new URL('./casos_respuesta.json', import.meta.url), 'utf8'));

test(`responde igual que Python en los ${datos.casos.length} casos`, () => {
  for (const [i, caso] of datos.casos.entries()) {
    const r = responder(caso.prob, datos.clases, datos.umbral_especie, datos.umbral_grupo,
      datos.grupos, datos.invasoras, datos.umbral_invasora);
    const obtenido = {
      nivel: r.nivel, respuesta: r.respuesta, posible_invasora: Boolean(r.posible_invasora),
      top3: r.top3.map(([nombre]) => nombre),
    };
    assert.deepEqual(obtenido, caso.esperado, `caso ${i}`);
  }
});

test('sin umbral de invasora, una invasora segura se nombra como especie', () => {
  const clases = ['Rosa mosqueta', 'Notro', 'Otra planta'];
  const r = responder([0.8, 0.15, 0.05], clases, 0.65, 0.85, {}, ['Rosa mosqueta'], null);
  assert.equal(r.nivel, 'especie');
});
