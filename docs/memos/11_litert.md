# Memo · Etapa 5f: el modelo en el navegador (LiteRT) y la demo pública

Notebook: [`11_litert.ipynb`](../../notebooks/11_litert.ipynb) · 11 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Por qué

- Hugging Face dejó de alojar gratis Spaces de Gradio (memo 10). Los Spaces **estáticos** siguen gratis.
- Si el modelo corre en el navegador, no hace falta servidor, y **la foto no sale del dispositivo**.
- El formato LiteRT (`.tflite`) es el mismo que va a usar la app móvil sin conexión, así que esto adelanta la etapa 6.

## Qué hice

- **Conversión** (`nativa/exportar.py`): de Keras a LiteRT con entrada fija `[1, 300, 300, 3]`, porque LiteRT.js no acepta dimensiones variables. Se generan dos versiones: float32 y float16, que pesa la mitad.
- **Comparación en validación** (notebook 11): misma respuesta de la app, mismo top-1 y diferencia de probabilidades entre el `.tflite` y el `.keras`. El criterio quedó fijado antes de mirar: se usa float16 si da la misma respuesta en al menos el 99,5 % de los casos.
- **Demo** ([`web/`](../../web/)): página con [LiteRT.js](https://ai.google.dev/edge/litert/web) 2.6.0. Baja el modelo del repo de Hugging Face y corre en CPU (WebAssembly).
- **Dos copias vigiladas:**
  - La regla de respuesta en JavaScript (`web/respuesta.js`) se prueba con 300 casos que calcula Python.
  - El redimensionado de la foto (`web/imagen.js`) reproduce `tf.image.resize` y se prueba contra TensorFlow.
  - GitHub corre esos tests en cada cambio.
- **Prueba de punta a punta** (con un modelo de prueba, antes de tener el real): Chromium sin GPU dio **las mismas probabilidades** que Python con el mismo `.tflite`, y tardó 0,15 s por foto.

## Errores encontrados en el camino

- La primera forma de convertir (pasándole el modelo de Keras al conversor como "objeto rastreable") producía un `.tflite` que devolvía **NaN** en un modelo chico. Se cambió la forma de convertir. Ahora un test verifica que el modelo convertido responda igual que el original, y el notebook se detiene si aparece un NaN.
- `config_app.json` podía tener `NaN`, que es válido en Python pero **no en JSON estricto**: el navegador no lo puede leer. El notebook 11 lo reemplaza por `null` antes de guardar.

## Decisiones (2026-12-11)

- **Demo en el navegador**, en lugar de pagar Hugging Face PRO o quedarse sin demo (Laura).
- **CPU (WebAssembly) y no WebGPU:** da los mismos resultados en todos los navegadores y alcanza para una foto por vez.

## Resultados

_Pendiente: comparación float16/float32 en validación, formato elegido y si la demo respondió igual a las 3 fotos de control._

## Aprendizajes

_Pendiente._

## Mis notas

### Conceptos involucrados

- **Inferencia en el dispositivo (*on-device*):**
- **Cuantización (float16):**
- **Paridad entre implementaciones (Python y JavaScript):**

### Preguntas para reflexionar

1. ¿Qué diferencia práctica hay entre "la foto se procesa en un servidor" y "la foto no sale del dispositivo" para alguien que fotografía plantas en su campo?
2. ¿Por qué el criterio para elegir float16 se fijó antes de ver la comparación?
3. Tener dos copias de la regla (Python y JavaScript) es un riesgo. ¿Qué lo hace aceptable acá? ¿Cuándo dejaría de serlo?
