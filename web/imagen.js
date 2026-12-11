// Preparar la foto igual que en Python (app/app.py → tf.image.resize).
//
// tf.image.resize usa interpolación bilineal con "half pixel centers" y sin
// antialias. El canvas del navegador redimensiona con otro método, así que lo
// hacemos a mano: si la foto llegara al modelo distinta de como la vio al
// entrenar, las respuestas podrían cambiar. `web/pruebas/imagen.test.js` lo
// compara con resultados de TensorFlow.

function pesos(tamanoSalida, tamanoEntrada) {
  const escala = tamanoEntrada / tamanoSalida;
  const bajo = new Int32Array(tamanoSalida);
  const alto = new Int32Array(tamanoSalida);
  const t = new Float32Array(tamanoSalida);
  for (let i = 0; i < tamanoSalida; i++) {
    const x = (i + 0.5) * escala - 0.5;
    const piso = Math.floor(x);
    bajo[i] = Math.max(piso, 0);
    alto[i] = Math.min(Math.ceil(x), tamanoEntrada - 1);
    t[i] = x - piso;
  }
  return { bajo, alto, t };
}

/**
 * Redimensiona una imagen RGBA (como la de un canvas) a `alto` × `ancho`.
 * Devuelve un Float32Array RGB con valores 0–255, en orden [fila, columna, canal].
 * El modelo trae su propio preprocesamiento: no hay que normalizar.
 */
export function redimensionar(rgba, anchoEntrada, altoEntrada, alto, ancho) {
  const f = pesos(alto, altoEntrada);
  const c = pesos(ancho, anchoEntrada);
  const salida = new Float32Array(alto * ancho * 3);
  for (let y = 0; y < alto; y++) {
    const filaArriba = f.bajo[y] * anchoEntrada;
    const filaAbajo = f.alto[y] * anchoEntrada;
    const ty = f.t[y];
    for (let x = 0; x < ancho; x++) {
      const tx = c.t[x];
      for (let k = 0; k < 3; k++) {
        const a = rgba[(filaArriba + c.bajo[x]) * 4 + k];
        const b = rgba[(filaArriba + c.alto[x]) * 4 + k];
        const d = rgba[(filaAbajo + c.bajo[x]) * 4 + k];
        const e = rgba[(filaAbajo + c.alto[x]) * 4 + k];
        const arriba = a + (b - a) * tx;
        const abajo = d + (e - d) * tx;
        salida[(y * ancho + x) * 3 + k] = arriba + (abajo - arriba) * ty;
      }
    }
  }
  return salida;
}
