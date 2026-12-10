# 🌿 Flora Patagónica IA

Reconocimiento de plantas autóctonas de la Patagonia a partir de una foto, usando redes neuronales y *transfer learning*.

> **Estado:** en desarrollo · Etapa 5 (prototipo web)

## ¿Por qué este proyecto?

Ya existen apps que reconocen plantas, como iNaturalist o Pl@ntNet. Este proyecto busca algo distinto:

- **Funcionar sin señal**, porque en la estepa y en la cordillera muchas veces no hay datos móviles.
- **Dar información local:** nombre común regional, usos tradicionales y si la planta es nativa o invasora.
- **Aprender**, documentando cada paso para que cualquiera pueda reproducirlo.

## Especies de la primera versión

15 especies de bosque andino y estepa, incluidas dos invasoras (rosa mosqueta y retama). La lista completa está en [`data/especies.csv`](data/especies.csv).

## Hoja de ruta

| Etapa | Contenido | Estado |
|---|---|---|
| 1. Datos | Descarga de fotos desde GBIF/iNaturalist, licencias, división de conjuntos | ✅ 10.536 fotos |
| 2. Modelo base | Transfer learning con EfficientNetV2-B0 (Keras), aumento de datos, ajuste fino | ✅ ~74 % en validación |
| 3. Evaluación | Matriz de confusión, top-3, umbral de "no estoy segura" | ✅ Diagnóstico: Nothofagus y "imán" coihue |
| 4. Mejoras | Experimentos: más fotos y más resolución (300 px) | ✅ 82,3 % en prueba (antes 77,7 %) |
| 4B. Respuesta | Especie, género (*Nothofagus*, *Berberis*) o "no estoy segura" | ✅ 76 % de respuestas útiles y correctas (antes 71,6 %) |
| 5. Aplicación | Prototipo web con Gradio (`app/app.py`), plantas fuera de la lista (46 % de falsas alarmas) y clase "otra planta", luego app móvil sin conexión | 🟡 Prototipo web listo |

## Estructura del repositorio

```
├── data/         listas de especies y créditos de las fotos (no las fotos)
├── docs/         plan y bitácora de aprendizaje por etapa
├── notebooks/    un notebook por etapa, explicado paso a paso
├── src/          código reutilizable
└── app/          prototipo de la aplicación
```

## Cómo empezar

1. Abrí [`notebooks/01_datos.ipynb`](notebooks/01_datos.ipynb) en [Google Colab](https://colab.research.google.com) (Archivo → Abrir cuaderno → GitHub).
2. Seguí las celdas en orden. Las fotos se guardan en tu Google Drive.

## Datos y créditos

Las fotos provienen de observaciones de [iNaturalist](https://www.inaturalist.org) con grado de investigación, obtenidas a través de [GBIF](https://www.gbif.org/dataset/50c9509d-22c7-4a22-a47d-8c48425ef4a7). Cada foto conserva la licencia elegida por su autor (CC0, CC BY o CC BY-NC); los créditos individuales están en `data/fotos.csv`. Las fotos no se redistribuyen en este repositorio.

## Licencia

El código se publica bajo licencia [MIT](LICENSE). Las fotos mantienen la licencia de sus autores.
