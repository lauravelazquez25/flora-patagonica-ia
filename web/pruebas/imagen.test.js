// El redimensionado del navegador tiene que dar lo mismo que tf.image.resize.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';

import { redimensionar } from '../imagen.js';

const datos = JSON.parse(readFileSync(new URL('./casos_imagen.json', import.meta.url), 'utf8'));

test('redimensiona igual que tf.image.resize (bilineal, half pixel centers)', () => {
  for (const c of datos.casos) {
    const salida = redimensionar(Uint8ClampedArray.from(c.rgba), c.ancho_entrada, c.alto_entrada, c.alto, c.ancho);
    assert.equal(salida.length, c.esperado.length);
    const peor = Math.max(...c.esperado.map((v, i) => Math.abs(v - salida[i])));
    assert.ok(peor < 1e-3, `${c.alto_entrada}x${c.ancho_entrada} → ${c.alto}x${c.ancho}: diferencia ${peor}`);
  }
});
