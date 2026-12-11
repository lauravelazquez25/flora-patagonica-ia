// Regla de respuesta de Nativa, igual que src/nativa/respuesta.py.
//
// Es una COPIA en JavaScript de la regla de Python, para que el modelo corra en
// el navegador. Para que no se separen, `web/pruebas/respuesta.test.js` la prueba
// con casos que genera Python (`scripts/generar_casos_web.py`): si alguien cambia
// la regla en un lado y no en el otro, los tests fallan.

export const OTRA = 'Otra planta';

function top(prob, clases, k) {
  const orden = [...prob.keys()].sort((a, b) => prob[b] - prob[a]);
  return orden.slice(0, k).map((i) => [clases[i], prob[i]]);
}

/**
 * Decide qué responderle a la persona para UNA foto.
 * @param {number[]|Float32Array} prob  probabilidades del modelo, una por clase
 * @returns {{nivel: string, respuesta: string, confianza: number, top3: Array, miembros?: string[], posible_invasora?: boolean}}
 */
export function responder(prob, clases, umbralEspecie, umbralGrupo, grupos, invasoras = [], umbralInvasora = null) {
  const top3 = top(prob, clases, 3);
  const [mejor, pMejor] = top3[0];

  if (mejor === OTRA) {
    return { nivel: 'otra', respuesta: 'No la conozco', confianza: pMejor, top3 };
  }
  if (invasoras.includes(mejor) && umbralInvasora !== null && umbralInvasora !== undefined && pMejor < umbralInvasora) {
    return { nivel: 'no_se', respuesta: 'No estoy segura', confianza: pMejor, top3, posible_invasora: true };
  }
  if (pMejor >= umbralEspecie) {
    return { nivel: 'especie', respuesta: mejor, confianza: pMejor, top3 };
  }
  for (const [nombreGrupo, miembros] of Object.entries(grupos)) {
    if (miembros.includes(mejor)) {
      const pGrupo = miembros.filter((m) => clases.includes(m)).reduce((s, m) => s + prob[clases.indexOf(m)], 0);
      if (pGrupo >= umbralGrupo) {
        return { nivel: 'grupo', respuesta: nombreGrupo, confianza: pGrupo, miembros, top3 };
      }
    }
  }
  return { nivel: 'no_se', respuesta: 'No estoy segura', confianza: pMejor, top3 };
}
