# 🌿 Flora Patagónica IA

Reconocimiento de plantas autóctonas de la Patagonia a partir de una foto, usando redes neuronales y *transfer learning*.

> **Estado:** en desarrollo · Etapa 5: prototipo web funcionando. En curso: enseñarle al modelo a decir "no la conozco".

## Qué hace distinto este proyecto

Ya existen apps excelentes para reconocer plantas, como Seek (iNaturalist) o Pl@ntNet, con miles de especies de todo el mundo. Este proyecto no compite en cobertura. Su apuesta es otra:

1. **Pensado para la Patagonia.** Elige especies de bosque andino y estepa, con nombres comunes regionales y fotos de la región (latitud −56° a −37°). Las apps generalistas cubren el mundo entero y no priorizan la flora local.
2. **Alerta de invasoras, con cuidado.** Avisa cuando la planta es una invasora (rosa mosqueta, retama). Además mide cuántas veces confunde una nativa con una invasora, porque ese error puede terminar en arrancar una planta que había que proteger.
3. **Honesto con la duda, con números.** Responde la especie, el género (*Nothofagus*, *Berberis*) o "no estoy segura". Los umbrales se eligieron en validación exigiendo un acierto ≥ 90 % al nombrar especie, y se informan los aciertos medidos en prueba.
4. **Mide lo que no sabe.** Evaluamos qué responde ante plantas que no están en la lista (46 % de falsas alarmas) y lo publicamos. Ahora estamos probando una solución, evaluada con especies que el modelo nunca vio.
5. **Abierto y en español, para aprender.** Cada decisión, cada experimento y cada error están explicados en notebooks y bitácoras, para que cualquiera pueda reproducirlo o usarlo como material de estudio.
6. **Sin señal** *(planificado, etapa 6)*. El objetivo es que funcione en el celular sin conexión, porque en la estepa y en la cordillera muchas veces no hay datos móviles.

Para el detalle de qué hacen los otros proyectos y apps, ver [`docs/trabajos_relacionados.md`](docs/trabajos_relacionados.md).

La app va a ser **siempre gratuita y sin fines de lucro**. Es una decisión de principios y también una condición de los datos: la mayoría de las fotos tienen licencia CC BY-NC.

## Especies de la primera versión

15 especies de bosque andino y estepa, incluidas dos invasoras (rosa mosqueta y retama). La lista completa está en [`data/especies.csv`](data/especies.csv).

## Hoja de ruta

| Etapa | Contenido | Notebook | Estado |
|---|---|---|---|
| 1. Datos | Descarga de fotos desde GBIF/iNaturalist, licencias, división de conjuntos | [01](notebooks/01_datos.ipynb) | ✅ 10.536 fotos |
| 2. Modelo base | Transfer learning con EfficientNetV2-B0 (Keras), aumento de datos, ajuste fino | [02](notebooks/02_modelo_base.ipynb) | ✅ 73,5 % en validación |
| 3. Evaluación | Matriz de confusión, top-3, umbral de "no estoy segura" | [03](notebooks/03_evaluacion.ipynb) | ✅ Diagnóstico: confusión entre *Nothofagus* |
| 4. Mejoras | Experimentos controlados: más fotos, más resolución (300 px), ambas | [04](notebooks/04_mejoras.ipynb) | ✅ 82,3 % en prueba (antes 77,7 %) |
| 4B. Respuesta | Especie, género (*Nothofagus*, *Berberis*) o "no estoy segura" | [05](notebooks/05_respuesta.ipynb) | ✅ 76,0 % de respuestas útiles y correctas (antes 71,6 %) |
| 5a. Prototipo web | Página con Gradio que usa el modelo y la regla tal como se midieron | [06](notebooks/06_prototipo.ipynb) | ✅ Funcionando |
| 5b. Plantas desconocidas | Qué responde ante 10 especies que no conoce | [07](notebooks/07_fuera_de_lista.ipynb) | ✅ 46 % de falsas alarmas: problema detectado |
| 5c. Clase "otra planta" | Entrenar con ~60 especies más para poder decir "no la conozco" | [08](notebooks/08_otra_planta.ipynb) | 🟡 En curso |
| 6. App móvil | Modelo convertido a LiteRT (TFLite), funciona sin conexión | — | ⚪ |

Cada etapa tiene su bitácora de aprendizaje en [`docs/bitacora/`](docs/bitacora/).

## Método, en breve

- **Datos.** Fotos de observaciones de iNaturalist con "grado de investigación" (identificación confirmada por la comunidad), en Argentina y Chile entre las latitudes −56° y −37°. Máximo 400 observaciones por especie, que luego se amplían a 1.000 para las cuatro especies más difíciles, solo en entrenamiento.
- **División 70 / 15 / 15 por observación, no por foto.** Una observación suele tener varias fotos de la misma planta. Si una quedara en entrenamiento y otra en prueba, la evaluación sería engañosamente buena (*data leakage*).
- **Modelo.** EfficientNetV2-B0 preentrenado en ImageNet, con una capa nueva de 15 salidas (softmax). Se entrena en dos etapas: primero solo la capa nueva y después un ajuste fino de las últimas 40 capas. Usa pesos por clase, *early stopping* y semilla fija (42), así que las corridas son reproducibles.
- **Disciplina de evaluación.** Toda decisión (qué experimento gana, qué umbrales usar) se toma con **validación**. El conjunto de **prueba** se usa una sola vez por decisión, para informar el resultado.
- **Regla de respuesta** ([`src/respuesta.py`](src/respuesta.py)). Sea *p* el vector de probabilidades:
  1. si max *p* ≥ 0,65, nombra la especie;
  2. si no, y la especie más probable pertenece a un género agrupado cuya probabilidad sumada es ≥ 0,80, nombra el género;
  3. si no, responde "no estoy segura" y muestra las 3 más probables.

  Los umbrales se eligieron en validación exigiendo un acierto ≥ 90 % al nombrar especie y ≥ 95 % al nombrar género.
- **Métrica principal: "respuestas útiles y correctas".** Es la fracción de fotos con una respuesta de especie o de género que además es correcta. La exactitud sola no alcanza: una app que responde "no sé" a todo nunca se equivoca, pero no sirve.

## Resultados actuales (conjunto de prueba)

| | Valor |
|---|---|
| Exactitud (15 clases, sin umbral) | 82,3 % |
| Responde especie / género / "no estoy segura" | 77,0 % / 4,6 % / 18,5 % |
| Acierto cuando nombra especie | 93,1 % |
| Acierto cuando nombra género | 95,9 % |
| Respuestas útiles y correctas | 76,0 % |

**Limitaciones conocidas:**

- **Ñire y lenga** se siguen confundiendo entre sí. Por eso existe la respuesta por género.
- **Calibración.** Hay errores con confianza alta, por ejemplo un michay tomado por coihue con 91 %. La confianza del modelo no es una probabilidad "honesta".
- **Conjunto cerrado.** El modelo siempre elige una de sus 15 especies. Ante 10 especies que no conoce, nombró una especie o un género en el 46 % de los casos, y subir el umbral no lo resuelve porque las confianzas de conocidas y desconocidas se superponen. En el notebook 08 se prueba una clase "otra planta", evaluada con especies que el modelo nunca vio.

## Cómo usarlo

Todo corre en [Google Colab](https://colab.research.google.com) (Archivo → Abrir cuaderno → GitHub), con los datos en tu Google Drive.

1. **Reproducir el proyecto:** corré los notebooks en orden, de `01` a `08`. Los que entrenan (02, 04 y 08) necesitan GPU.
2. **Probar la app:** abrí [`06_prototipo.ipynb`](notebooks/06_prototipo.ipynb). Genera una página web con un enlace público temporal, que se puede abrir desde el celular. En una computadora con el modelo entrenado: `python app/app.py --modelos RUTA/A/modelos`.

## Estructura del repositorio

```
├── data/         lista de especies (no las fotos)
├── docs/         plan y bitácora de aprendizaje por etapa
├── notebooks/    un notebook por etapa, explicado paso a paso
├── src/          código reutilizable (descarga, datos, entrenamiento, regla de respuesta)
└── app/          prototipo web (Gradio)
```

## Datos y créditos

Las fotos provienen de observaciones de [iNaturalist](https://www.inaturalist.org) con grado de investigación, obtenidas a través de [GBIF](https://www.gbif.org/dataset/50c9509d-22c7-4a22-a47d-8c48425ef4a7). Cada foto conserva la licencia elegida por su autor: CC0, CC BY, CC BY-SA, CC BY-NC o CC BY-NC-SA. Las fotos con licencia **ND** (sin obras derivadas) se excluyen del entrenamiento. Los notebooks generan una tabla con autor, licencia y enlace de cada foto. Las fotos no se redistribuyen en este repositorio.

## Licencia

El código se publica bajo licencia [MIT](LICENSE). Las fotos mantienen la licencia de sus autores.
