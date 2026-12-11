# Memo · Ordenar el código: paquete, tests y chequeos automáticos

PRs 18 a 23 · 11 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Por qué

- Antes de publicar el modelo y la demo en Hugging Face, el código tenía que poder usarse fuera de los notebooks: la misma regla de respuesta en la app web, después en el celular, y en cualquier computadora.
- Varias funciones (predecir, top-k, falsas alarmas, alertas falsas) estaban **copiadas en varios notebooks**. Una corrección en una copia no llegaba a las otras: un riesgo de medir distinto sin darse cuenta.
- Sin tests, la única forma de saber si un cambio rompía algo era volver a correr los notebooks con GPU.

## Qué hice

| Paso | PR | Cambio |
|---|---|---|
| 0 | 18 | Borrar las salidas del notebook 05 (2,5 MB con 8 fotos de iNaturalist embebidas sin su atribución) |
| 1 | 19 | Paquete instalable **`nativa`** en `src/nativa/` con `pyproject.toml`. En Colab cada notebook lo instala solo; en una computadora, `pip install -e ".[ml,app]"` |
| 2 | 20 | Funciones repetidas a [`nativa/evaluacion.py`](../../src/nativa/evaluacion.py). El notebook 02 conserva sus funciones escritas a mano, porque es el que enseña cómo funcionan |
| extra | 21 | Botón **"Abrir en Colab"** en cada notebook y en el README |
| 3 | 22 | 30 tests con **pytest** en [`tests/`](../../tests/) |
| 4 | 23 | **GitHub Actions** corre ruff y pytest en cada *pull request* |
| 5 | este | README: sección para desarrollar, insignia de CI, estructura nueva |

## Qué cubren los tests

- **Regla de respuesta:** cada camino (especie, grupo, "no estoy segura", "no la conozco", alerta de invasora que no alcanza su umbral).
- **Métricas:** exactitud por observación, falsas alarmas, alertas falsas, con ejemplos calculados a mano.
- **Datos:** que la división por observación **no mezcle** fotos de una misma observación entre entrenamiento, validación y prueba. Se comprobó rompiendo la función a propósito: dos tests fallaron, como debían.
- **Descarga de GBIF:** sin conexión real (la API se simula).
- **Repositorio:** ningún notebook con salidas guardadas; `especies.csv` con 15 especies y su estado (nativa / invasora) coherente con los grupos.

## Decisiones (2026-12-11)

- **Nombre del paquete:** `nativa`, igual que la app.
- **`--no-deps` en Colab:** instalar el paquete sin tocar el TensorFlow que trae Colab, que ya funciona con su GPU.
- **Tests sin TensorFlow ni fotos:** corren en un segundo en cualquier máquina, y por eso GitHub puede correrlos en cada cambio.
- **`zip(..., strict=True)`:** ruff marcó 6 lugares. Si predicciones y etiquetas tuvieran largos distintos, antes se recortaba en silencio y la métrica salía mal; ahora da error.
- **Pendiente, propuesta aparte:** las fotos del notebook 05 siguen en el historial de git. Sacarlas exige reescribir el historial, que cambia todos los commits.

## Aprendizajes

- Un test que nunca vi fallar no prueba nada: romper el código a propósito muestra si el test lo atrapa.
- Tener una sola copia de cada función es lo que garantiza que la app responde con la misma regla que se midió en los notebooks.

## Mis notas

### Conceptos involucrados

- **Paquete instalable y *src layout*:**
- **Test unitario:**
- **Integración continua (CI):**
- **Linter (ruff):**

### Preguntas para reflexionar

1. ¿Qué parte del proyecto te daría más miedo cambiar sin tests? ¿Está cubierta?
2. ¿Por qué el notebook 02 conserva sus funciones escritas a mano si ya están en el paquete?
