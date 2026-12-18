# 🌱 Nativa · flora patagónica

[![CI](https://github.com/lauravelazquez25/flora-patagonica-ia/actions/workflows/ci.yml/badge.svg)](https://github.com/lauravelazquez25/flora-patagonica-ia/actions/workflows/ci.yml)
[![Demo en Hugging Face](https://img.shields.io/badge/%F0%9F%8C%B1%20Demo-Hugging%20Face-1F4D3A)](https://huggingface.co/spaces/lauvelazquez/nativa)
[![Modelo](https://img.shields.io/badge/Modelo-CC%20BY--NC--SA%204.0-6F8A2E)](https://huggingface.co/lauvelazquez/nativa-flora-patagonica)

Reconocimiento de plantas nativas de la Patagonia a partir de una foto, con redes neuronales y *transfer learning*. El modelo **corre en el dispositivo**: la foto no sale del celular.

### 👉 [Probá la demo](https://huggingface.co/spaces/lauvelazquez/nativa) · [Ficha del modelo](https://huggingface.co/lauvelazquez/nativa-flora-patagonica)

<!-- CAPTURA -->

| En números (conjunto de prueba) | |
|---|---|
| Acierto cuando nombra una especie | **94,3 %** |
| Respuestas útiles y correctas (especie o género) | **70,7 %** |
| Precisión de la alerta de invasora | **97,7 %** |
| Plantas nunca vistas que reciben un nombre (falsas alarmas) | **15,0 %** (antes 46 %) |
| Versión para el navegador (LiteRT, float16) | **11,9 MB**, misma respuesta que el original en 600 de 600 fotos de validación |

> **Estado:** versión 1 completa y publicada. Reconoce 15 especies del bosque andino y la estepa, responde con el género o "no estoy segura" cuando duda, dice "no la conozco" ante plantas que no aprendió y avisa con cuidado cuando ve una invasora. La app móvil sin conexión queda como [trabajo futuro](#trabajo-futuro).

## Qué hace distinto este proyecto

Ya existen apps excelentes para reconocer plantas, como Seek (iNaturalist) o Pl@ntNet, con miles de especies de todo el mundo. Este proyecto no compite en cobertura. Su apuesta es otra:

1. **Pensado para la Patagonia.** Elige especies de bosque andino y estepa, con nombres comunes regionales y fotos de la región (latitud −56° a −37°). Las apps generalistas cubren el mundo entero y no priorizan la flora local.
2. **Alerta de invasoras, con cuidado.** Avisa cuando la planta es una invasora (rosa mosqueta, retama). Como confundir una nativa con una invasora puede terminar en arrancar una planta que había que proteger, a la alerta se le exige más confianza que al resto: en prueba acierta el 97,7 % de las veces que avisa.
3. **Honesto con la duda, con números.** Responde la especie, el género (*Nothofagus*, *Berberis*) o "no estoy segura". Los umbrales se eligieron en validación exigiendo un acierto ≥ 90 % al nombrar especie, y se informan los aciertos medidos en prueba.
4. **Mide lo que no sabe.** Evaluamos qué responde ante plantas que no están en la lista y lo publicamos. Con una clase "otra planta" las falsas alarmas bajaron de 46 % a 17,5 %, medido con 10 especies que el modelo nunca vio.
5. **Abierto y en español, para aprender.** Cada decisión, cada experimento y cada error están explicados en notebooks y memos, para que cualquiera pueda reproducirlo o usarlo como material de estudio.
6. **En el dispositivo.** La demo ya corre el modelo en el navegador (LiteRT.js), sin servidor. El paso siguiente es una app que funcione **sin señal**, porque en la estepa y en la cordillera muchas veces no hay datos móviles.

Para el detalle de qué hacen los otros proyectos y apps, ver [`docs/trabajos_relacionados.md`](docs/trabajos_relacionados.md).

La app va a ser **siempre gratuita y sin fines de lucro**. Es una decisión de principios y también una condición de los datos: la mayoría de las fotos tienen licencia CC BY-NC.

## Tecnologías y técnicas

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?logo=keras&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?logo=googlecolab&logoColor=white)
![Git](https://img.shields.io/badge/Git%20%2F%20GitHub-F05032?logo=git&logoColor=white)

| Área | Herramientas | Para qué se usaron |
|---|---|---|
| Lenguaje | **Python 3** | Todo el proyecto: paquete instalable `nativa` (en `src/`) y notebooks |
| Deep learning | **TensorFlow**, **Keras 3** | Transfer learning con **EfficientNetV2-B0** (ImageNet), aumento de datos, ajuste fino en dos etapas, *early stopping*, pesos por clase y pipeline de imágenes con `tf.data` |
| Evaluación | **scikit-learn** | Matriz de confusión, precisión, *recall* y reporte por clase |
| Datos | **pandas**, **NumPy**, **Pillow** | Tablas de fotos, licencias y división de conjuntos; manejo de imágenes (incluida la orientación EXIF de fotos de celular) |
| Visualización | **Matplotlib** | Curvas de entrenamiento, histogramas de confianza, curvas de costo de umbrales |
| Obtención de datos | **API REST de GBIF**, **requests**, **urllib3** | Descarga de fotos de iNaturalist con paginación, reintentos con espera exponencial y respeto de `Retry-After` |
| Aplicación | **Gradio** | Prototipo web: subir o sacar una foto y obtener la respuesta, con enlace público para probar desde el celular |
| Entorno | **Google Colab** (GPU T4), **Google Drive**, **Jupyter** | Entrenamiento con GPU, almacenamiento persistente, notebooks explicados paso a paso |
| Control de versiones | **Git**, **GitHub** | Una rama y un *pull request* por etapa, con historial documentado |
| Calidad de código | **pytest**, **ruff**, **GitHub Actions** | Tests de la regla de respuesta, las métricas y la división de datos (sin fuga entre conjuntos); estilo de código; chequeos automáticos en cada *pull request* |
| En el navegador | **LiteRT** (ex TensorFlow Lite), **LiteRT.js**, **JavaScript** | Modelo convertido a `.tflite` (float16) que corre en el dispositivo: la demo no necesita servidor y la foto no sale del celular. Mismo formato para la futura app móvil |
| Publicación | **Hugging Face Hub** | Repo del modelo con ficha (*model card*) y créditos de cada foto; demo como Space estático |

**Técnicas de ML aplicadas:** *transfer learning* y *fine-tuning*; división por observación para evitar *data leakage*; experimentos controlados (una variable por vez, semilla fija); selección de modelo y umbrales solo con validación; clasificación jerárquica (especie / género / "no sé"); métricas orientadas al uso (cobertura vs. acierto); evaluación de conjunto abierto (*open-set*) con especies nunca vistas; clase de rechazo ("otra planta") y umbral específico para alertas de alto costo (invasoras).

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
| 5c. Clase "otra planta" | Entrenar con ~60 especies más para poder decir "no la conozco" | [08](notebooks/08_otra_planta.ipynb) | ✅ Falsas alarmas 46 % → 17,5 % (útiles 76,0 → 72,6 %) |
| 5d. Umbrales y alerta de invasora | Elegir de nuevo los umbrales y exigir más confianza para avisar "invasora" | [09](notebooks/09_umbrales.ipynb) | ✅ Precisión de la alerta 94,8 → 97,7 % |
| 5e. Publicación del modelo | Modelo con ficha y créditos de cada foto en Hugging Face | [10](notebooks/10_publicar.ipynb) | ✅ Publicado |
| [11](notebooks/11_litert.ipynb) | El modelo en el navegador: LiteRT y la demo pública |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/11_litert.ipynb) |
| 5f. Demo en el navegador | Modelo convertido a LiteRT; la demo corre en el dispositivo (Space estático gratis) | [11](notebooks/11_litert.ipynb) | ✅ Publicada |
| 6. App móvil | App sin conexión con el mismo modelo LiteRT | — | ⚪ [Trabajo futuro](#trabajo-futuro) |

Cada etapa tiene su memo en [`docs/memos/`](docs/memos/), con lo que se hizo, las decisiones, los resultados medidos y lo aprendido.

## Método, en breve

- **Datos.** Fotos de observaciones de iNaturalist con "grado de investigación" (identificación confirmada por la comunidad), en Argentina y Chile entre las latitudes −56° y −37°. Máximo 400 observaciones por especie, que luego se amplían a 1.000 para las cuatro especies más difíciles, solo en entrenamiento.
- **División 70 / 15 / 15 por observación, no por foto.** Una observación suele tener varias fotos de la misma planta. Si una quedara en entrenamiento y otra en prueba, la evaluación sería engañosamente buena (*data leakage*).
- **Modelo.** EfficientNetV2-B0 preentrenado en ImageNet, con una capa nueva de 15 salidas (softmax). Se entrena en dos etapas: primero solo la capa nueva y después un ajuste fino de las últimas 40 capas. Usa pesos por clase, *early stopping* y semilla fija (42), así que las corridas son reproducibles.
- **Disciplina de evaluación.** Toda decisión (qué experimento gana, qué umbrales usar) se toma con **validación**. El conjunto de **prueba** se usa una sola vez por decisión, para informar el resultado.
- **Regla de respuesta** ([`src/nativa/respuesta.py`](src/nativa/respuesta.py)). Sea *p* el vector de probabilidades:
  1. si la más probable es "otra planta", responde "no la conozco";
  2. si es una invasora, solo la nombra con *p* ≥ 0,86 (si no, "no estoy segura");
  3. si max *p* ≥ 0,65, nombra la especie;
  4. si no, y la especie más probable pertenece a un género agrupado cuya probabilidad sumada es ≥ 0,85, nombra el género;
  5. si no, responde "no estoy segura" y muestra las 3 más probables.

  Los umbrales se eligieron en validación ([notebook 09](notebooks/09_umbrales.ipynb)) exigiendo un acierto ≥ 90 % al nombrar especie, ≥ 95 % al nombrar género y ≥ 97 % al dar la alerta de invasora.
- **Métrica principal: "respuestas útiles y correctas".** Es la fracción de fotos con una respuesta de especie o de género que además es correcta. La exactitud sola no alcanza: una app que responde "no sé" a todo nunca se equivoca, pero no sirve.

## Resultados actuales (conjunto de prueba)

Modelo con clase "otra planta" y umbrales del notebook 09.

| | Valor |
|---|---|
| Acierto cuando nombra especie | 94,3 % |
| Acierto cuando nombra género | 96,2 % |
| "No estoy segura" / "no la conozco" (15 conocidas) | 22,3 % / 2,8 % |
| Respuestas útiles y correctas | 70,7 % |
| Alerta de invasora: precisión / detección | 97,7 % / 66,7 % |
| Falsas alarmas con 10 especies nunca vistas | 15,0 % |

**Limitaciones conocidas:**

- **Ñire y lenga** se siguen confundiendo entre sí. Por eso existe la respuesta por género.
- **Calibración.** Hay errores con confianza alta, por ejemplo un michay tomado por coihue con 91 %. La confianza del modelo no es una probabilidad "honesta".
- **Conjunto cerrado.** El modelo siempre elige una de sus 15 especies. Ante 10 especies que no conoce, nombró una especie o un género en el 46 % de los casos, y subir el umbral no lo resuelve porque las confianzas de conocidas y desconocidas se superponen. Con la clase "otra planta" (notebook 08) y los umbrales del notebook 09 bajó a 15,0 %, pero todavía 1 de cada 7 plantas desconocidas recibe un nombre (parrilla y maitén son las que más engañan).
- **Solo flora silvestre.** No aprendió plantas de interior ni de jardín: con ellas puede equivocarse con mucha seguridad. La demo lo avisa.
- **Detección de invasoras.** La alerta pide mucha confianza, así que 1 de cada 3 fotos de rosa mosqueta o retama recibe "no estoy segura" (la invasora aparece entre las 3 opciones). Incluso sin ese umbral, 1 de cada 4 no se reconocía.

## Cómo usarlo

Todo corre en [Google Colab](https://colab.research.google.com), con los datos en tu Google Drive. El botón **Abrir en Colab** abre la última versión de cada notebook directo desde GitHub. Para guardar tus cambios, usá *Archivo → Guardar una copia en Drive*.

| # | Notebook | Necesita | Abrir |
|---|---|---|---|
| [01](notebooks/01_datos.ipynb) | Conseguir y preparar los datos |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/01_datos.ipynb) |
| [02](notebooks/02_modelo_base.ipynb) | Primer modelo: transfer learning | ⚡ GPU | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/02_modelo_base.ipynb) |
| [03](notebooks/03_evaluacion.ipynb) | Evaluación honesta del modelo |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/03_evaluacion.ipynb) |
| [04](notebooks/04_mejoras.ipynb) | Mejorar el modelo donde falla | ⚡ GPU | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/04_mejoras.ipynb) |
| [05](notebooks/05_respuesta.ipynb) | Responder con honestidad: especie, género o "no estoy segura" |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/05_respuesta.ipynb) |
| [06](notebooks/06_prototipo.ipynb) | Prototipo web: la primera versión que se puede usar |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/06_prototipo.ipynb) |
| [07](notebooks/07_fuera_de_lista.ipynb) | ¿Qué hace la app con una planta que no conoce? |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/07_fuera_de_lista.ipynb) |
| [08](notebooks/08_otra_planta.ipynb) | Enseñarle al modelo a decir "no la conozco" | ⚡ GPU | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/08_otra_planta.ipynb) |
| [09](notebooks/09_umbrales.ipynb) | Umbrales para el modelo nuevo y una alerta de invasora más exigente |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/09_umbrales.ipynb) |
| [10](notebooks/10_publicar.ipynb) | Publicar el modelo y la demo en Hugging Face |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/10_publicar.ipynb) |

1. **Reproducir el proyecto:** corré los notebooks en orden, de `01` a `09` (el `10` y el `11` publican en Hugging Face). En Colab, cada notebook instala el paquete solo. En tu computadora, instalalo una vez desde la raíz del repo con `pip install -e ".[ml,app]"`. Los que entrenan (02, 04 y 08) necesitan GPU.
2. **Probar la app:** la demo pública corre en el navegador: [huggingface.co/spaces/lauvelazquez/nativa](https://huggingface.co/spaces/lauvelazquez/nativa). Para el prototipo con Gradio, abrí [`06_prototipo.ipynb`](notebooks/06_prototipo.ipynb). Genera una página web con un enlace público temporal, que se puede abrir desde el celular. En una computadora con el modelo entrenado: `python app/app.py --modelos RUTA/A/modelos`.
3. **Modificar el código:** instalá el paquete con las herramientas de desarrollo y corré los mismos chequeos que GitHub corre en cada *pull request*:

   ```bash
   pip install -e ".[dev]"
   ruff check .   # estilo y errores comunes
   pytest         # tests (no necesitan TensorFlow ni las fotos)
   node --test 'web/pruebas/*.test.js'   # la demo web responde igual que Python
   ```

   Antes de subir un notebook, borrá sus salidas (en Colab, menú *Edit → Clear all outputs*). Un test lo verifica, porque las salidas pueden incluir fotos de iNaturalist sin su atribución.

## Cuadernos de estudio

Para entender el proyecto a fondo, la carpeta [`notebooks/estudio/`](notebooks/estudio/) tiene 7 cuadernos que explican las técnicas, las bibliotecas y cada función que usamos. Corren solos en Colab, con una muestra chica de fotos.

| # | Cuaderno | Explica los notebooks | Necesita | Abrir |
|---|---|---|---|---|
| [E1](notebooks/estudio/e1_herramientas.ipynb) | Las herramientas: Python, NumPy y pandas | todos |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e1_herramientas.ipynb) |
| [E2](notebooks/estudio/e2_datos.ipynb) | Conseguir los datos: una API, licencias y una división sin trampas | 01 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e2_datos.ipynb) |
| [E3](notebooks/estudio/e3_imagenes.ipynb) | Imágenes como números: tensores, `tf.data` y aumento de datos | 02 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e3_imagenes.ipynb) |
| [E4](notebooks/estudio/e4_transfer_learning.ipynb) | Redes convolucionales y transfer learning | 02, 04, 08 | GPU recomendada | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e4_transfer_learning.ipynb) |
| [E5](notebooks/estudio/e5_evaluacion.ipynb) | Evaluar con honestidad | 03, 04 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e5_evaluacion.ipynb) |
| [E6](notebooks/estudio/e6_decidir.ipynb) | Decidir con incertidumbre: umbrales, grupos y plantas desconocidas | 05, 07, 08, 09 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e6_decidir.ipynb) |
| [E7](notebooks/estudio/e7_del_modelo_a_la_app.ipynb) | Del modelo a la app: guardar, Gradio, LiteRT y Hugging Face | 06, 10, 11 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e7_del_modelo_a_la_app.ipynb) |

## Estructura del repositorio

```
├── data/         lista de especies (no las fotos)
├── docs/         plan y memos de cada etapa
├── notebooks/    un notebook por etapa, explicado paso a paso; estudio/: cuadernos para aprender las técnicas
├── src/nativa/   paquete instalable: descarga, datos, entrenamiento, evaluación, regla de respuesta
├── tests/        tests con pytest
├── app/          prototipo web (Gradio)
├── web/          demo que corre en el navegador (LiteRT.js), con sus tests
├── space/        ficha del Space estático de Hugging Face
├── scripts/      genera los casos que comparan la demo web con Python
├── .github/workflows/  chequeos automáticos (ruff + pytest) en cada pull request
└── pyproject.toml  dependencias y configuración del paquete, de ruff y de pytest
```

## Trabajo futuro

- **App móvil sin conexión.** Lo más difícil ya está hecho: el modelo convertido a LiteRT (`modelo_otra.tflite`, 11,9 MB) está publicado y verificado contra el original. Falta la app (Android primero) con la misma regla de respuesta y sus tests de paridad.
- **Calibración** (*temperature scaling*). Hoy el modelo a veces se equivoca muy seguro, como con plantas de interior. Calibrarlo haría que "90 % de confianza" signifique de verdad acertar 9 de cada 10.
- **Un examen nuevo de plantas nunca vistas.** Las 10 especies del notebook 07 ya se usaron para decidir. Para seguir ajustando hace falta otro conjunto, que no se haya mirado.
- **Más especies y una ficha por especie:** cómo distinguirla de las parecidas y qué hacer con las invasoras.
- **Aportar a la ciencia ciudadana:** registrar observaciones sin conexión y subirlas a iNaturalist.

## Datos y créditos

Las fotos provienen de observaciones de [iNaturalist](https://www.inaturalist.org) con grado de investigación, obtenidas a través de [GBIF](https://www.gbif.org/dataset/50c9509d-22c7-4a22-a47d-8c48425ef4a7). Cada foto conserva la licencia elegida por su autor: CC0, CC BY, CC BY-SA, CC BY-NC o CC BY-NC-SA. Las fotos con licencia **ND** (sin obras derivadas) se excluyen del entrenamiento. Los notebooks generan una tabla con autor, licencia y enlace de cada foto. Las fotos no se redistribuyen en este repositorio.

## Licencia

El código se publica bajo licencia [MIT](LICENSE). Las fotos mantienen la licencia de sus autores.
