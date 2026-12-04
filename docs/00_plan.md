# Plan del proyecto

El plan completo, con las alternativas que discutimos y sus argumentos, está resumido acá.

## Decisiones tomadas

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-04 | Clasificador de imágenes con transfer learning | Permite buenos resultados con pocas fotos por especie |
| 2026-12-04 | Bosque andino **y** estepa | Representa mejor la región, aunque la estepa tiene menos fotos |
| 2026-12-04 | 15 especies iniciales (13 nativas, 2 invasoras) | Alcance manejable; las invasoras suman un uso práctico |
| 2026-12-04 | Fotos de iNaturalist vía GBIF, Argentina y Chile, latitud -56 a -37 | Fuente abierta, identificaciones verificadas, licencias claras |
| 2026-12-04 | Google Colab + Keras/TensorFlow | Sin instalación, GPU gratis, camino directo a una app móvil |
| 2026-12-04 | División por observación, no por foto | Evita fuga de datos entre entrenamiento y prueba |
| 2026-12-04 | **La app será siempre gratuita y sin fines de lucro** | El 78 % de las fotos (8.263 de 10.536) tiene licencia CC no comercial; un uso comercial dejaría ~150 fotos por especie |
| 2026-12-04 | Excluir las 22 fotos con licencia BY-NC-ND; mantener las BY-SA (atribuidas) | No está claro si un modelo entrenado cuenta como obra derivada; ND es la más restrictiva y su costo es mínimo |

## Riesgos identificados

- **Desbalance de clases:** algunas especies tienen muchas más fotos que otras.
- **Estacionalidad:** predominan fotos de verano y de plantas en flor.
- **Sesgo geográfico:** las fotos se concentran en zonas turísticas.
- **Especies fuera de la lista:** el modelo siempre elige alguna; hace falta un umbral de confianza.
