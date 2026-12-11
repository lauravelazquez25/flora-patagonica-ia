# En qué se diferencia de otros proyectos

Primero, la comparación. Después, para quien quiera el contexto, qué hace cada proyecto o app parecida. Los datos se verificaron en diciembre de 2026, en las fuentes enlazadas.

## Qué distingue a este proyecto

| | Seek / Pl@ntNet | Flora Patagónica IA |
|---|---|---|
| Cobertura | Global, miles de especies | Regional: 15 especies de bosque andino y estepa |
| Respuesta cuando duda | Niveles taxonómicos (Seek) | Especie, género o "no estoy segura", con umbrales elegidos y medidos en validación |
| Invasoras | No es su foco | Alerta de invasora (rosa mosqueta, retama), con cuidado especial para no marcar nativas |
| Plantas desconocidas | — | Medido (46 % de falsas alarmas) y en tratamiento con la clase "otra planta" |
| Sin conexión | Sí (Seek) | Planificado (etapa 6, LiteRT) |
| Documentación | Apps terminadas: el proceso no se explica paso a paso | Cada paso explicado en español, para aprender y reproducir |

Para ser justas: en cobertura y en pulido, las apps generalistas son muy superiores. La apuesta de este proyecto es el **contexto local**, la **honestidad sobre lo que no sabe** y el **valor educativo**.

## Contexto: otros proyectos y apps

### Apps generalistas

#### Seek by iNaturalist

App gratuita hecha por el equipo de [iNaturalist](https://www.inaturalist.org), una iniciativa de la California Academy of Sciences y la National Geographic Society. Es la misma comunidad de donde salen nuestras fotos. Según su [guía de uso (2020)](https://static.inaturalist.org/wiki_page_attachments/SeekUserGuide2020.pdf):

- Identifica plantas, animales y hongos con la cámara, **en tiempo real y en el propio celular**: la identificación no necesita internet.
- Muestra un "medidor" que avanza por 7 niveles taxonómicos, de reino a especie. Si no llega a especie, **se queda en el género, la familia o el orden**.
- No pide cuenta. Iniciar sesión es opcional y sirve para subir observaciones a iNaturalist.

👉 Es la referencia más directa: también funciona sin conexión y también responde por niveles. Llegamos a la respuesta por género (etapa 4B) por nuestro lado, y que una app profesional use la misma idea refuerza el diseño.

#### Pl@ntNet

[Pl@ntNet](https://plantnet.org) es una app de identificación de plantas basada en ciencia ciudadana, con decenas de miles de especies de todo el mundo. En cobertura no compite con un proyecto de 15 especies.

### Proyectos académicos

#### Flora nativa de Chile (Frontiers in Plant Science, 2023)

[*Deep learning for Chilean native flora classification: a comparative analysis*](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1211490/full). Compara redes profundas para clasificar especies nativas chilenas. Es el trabajo más cercano a nuestra región, y algunas especies seguramente se superponen con las nuestras. *Pendiente: leerlo y anotar especies, modelos y resultados.*

#### Floralens (Portugal, 2024)

[*Floralens: a Deep Learning Model for the Portuguese Native Flora*](https://arxiv.org/abs/2403.12072). Es el proyecto más parecido al nuestro en espíritu:

- 1.678 especies nativas de Portugal.
- Fotos de iNaturalist, Observation.org y Pl@ntNet obtenidas **a través de GBIF**, como hicimos nosotras, más fotos de la base botánica FloraOn.
- Entrenado con Google AutoML Vision. Exactitud top-1 de 0,67 y top-5 de 0,86 en su conjunto de prueba.
- Se usa en el sitio y la app Biolens, que funciona sin conexión con el modelo en TFLite.
- Publicaron el conjunto de datos en Zenodo. El artículo no enlaza el código ni los pesos del modelo.

## Tarea para la bitácora: comparar con Seek

Probá Seek con **las mismas fotos** que usaste en el prototipo (notebook 06) y anotá:

| Foto | Especie real | Seek (nivel y nombre) | Nuestra app (nivel y nombre) |
|---|---|---|---|
| | | | |

Prestá atención a tres cosas:

1. **Hojas de lenga y ñire.** ¿Seek llega a especie, o se queda en *Nothofagus*?
2. **Una planta que no está en nuestra lista.** Ahí Seek debería ganar. ¿Por cuánto?
3. **Una invasora.** ¿Seek te avisa algo?

Y una pregunta incómoda para pensar: **¿qué gana alguien usando esta app en vez de Seek?** Si la respuesta no convence, eso también es información valiosa.
