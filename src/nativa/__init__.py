"""Nativa: reconocimiento de flora patagónica con transfer learning.

Módulos:
- `descarga_gbif`: buscar especies y bajar fotos de iNaturalist vía GBIF.
- `datos`: preparar las fotos y armar los datasets de TensorFlow.
- `entrenamiento`: construir y entrenar el modelo (EfficientNetV2-B0).
- `respuesta`: la regla que decide qué le responde la app a cada foto.
- `evaluacion`: métricas para medir el modelo y la regla (top-3, falsas alarmas, etc.).
- `exportar`: convertir el modelo a LiteRT (.tflite) para el navegador y el celular.
- `muestra`: una muestra chica de fotos para los cuadernos de estudio (`notebooks/estudio/`).
"""

__version__ = "0.1.0"
