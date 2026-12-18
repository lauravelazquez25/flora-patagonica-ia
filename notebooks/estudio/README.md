# Cuadernos de estudio

Los notebooks `01` a `11` **hacen** el proyecto: bajan 10.000 fotos, entrenan durante horas y guardan resultados en Drive. Estos cuadernos **explican** cómo y por qué se hizo cada cosa: las técnicas de machine learning, las bibliotecas y cada función que usamos, con la forma en que se usó en el proyecto y el archivo donde aparece.

Se diferencian en dos cosas:

- **Corren solos.** No necesitan las fotos del proyecto: el cuaderno E2 baja una muestra chica (lenga, ñire, notro y amancay, unas 200 fotos) con las mismas funciones del notebook 01, y los demás la reutilizan. Con `GUARDAR_EN_DRIVE = True` (por defecto), la muestra y el modelo de estudio quedan en `MyDrive/flora-patagonica-ia/estudio`.
- **Están pensados para estudiar.** Cada sección tiene la idea, la función (qué recibe, qué devuelve) y su uso en el proyecto. Al final hay ejercicios y preguntas de cierre, algunos de código y otros para discutir.

| # | Cuaderno | Explica los notebooks | Necesita | Abrir |
|---|---|---|---|---|
| [E1](e1_herramientas.ipynb) | Las herramientas: Python, NumPy y pandas | todos |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e1_herramientas.ipynb) |
| [E2](e2_datos.ipynb) | Conseguir los datos: una API, licencias y una división sin trampas | 01 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e2_datos.ipynb) |
| [E3](e3_imagenes.ipynb) | Imágenes como números: tensores, `tf.data` y aumento de datos | 02 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e3_imagenes.ipynb) |
| [E4](e4_transfer_learning.ipynb) | Redes convolucionales y transfer learning | 02, 04, 08 | GPU recomendada | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e4_transfer_learning.ipynb) |
| [E5](e5_evaluacion.ipynb) | Evaluar con honestidad | 03, 04 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e5_evaluacion.ipynb) |
| [E6](e6_decidir.ipynb) | Decidir con incertidumbre: umbrales, grupos y plantas desconocidas | 05, 07, 08, 09 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e6_decidir.ipynb) |
| [E7](e7_del_modelo_a_la_app.ipynb) | Del modelo a la app: guardar, Gradio, LiteRT y Hugging Face | 06, 10, 11 |  | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lauravelazquez25/flora-patagonica-ia/blob/main/notebooks/estudio/e7_del_modelo_a_la_app.ipynb) |

**Orden sugerido:** de E1 a E7. E4 entrena el modelo de estudio que usan E5, E6 y E7; si no está, esos cuadernos lo entrenan solos.

**Con la muestra, los números no son los del proyecto.** Cuatro especies y unas decenas de fotos de validación alcanzan para ver cómo funciona cada técnica, pero no para medir: los resultados varían mucho entre corridas. Los cuadernos citan los resultados reales del proyecto donde corresponde.

Antes de subir un cuaderno a GitHub, hay que borrar sus salidas (*Editar → Borrar todas las salidas*): pueden incluir fotos de iNaturalist sin su atribución. Un test lo verifica.
