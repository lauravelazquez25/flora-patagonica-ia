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

Comparación en 600 fotos de validación (2026-12-11):

| | Diferencia máxima | Diferencia media | Mismo top-1 | Misma respuesta | MB |
|---|---|---|---|---|---|
| float32 | 3,2 × 10⁻⁶ | 5,7 × 10⁻⁸ | 100 % | 100 % | 23,5 |
| float16 | 6,0 × 10⁻³ | 1,1 × 10⁻⁴ | 100 % | 100 % | **11,9** |

- **Se eligió float16**: pesa la mitad y no cambió ninguna respuesta.
- Fotos de control (`.tflite`):
  - una lenga → **"No la conozco"** (Otra planta 45 %, Ñire 23 %, Lenga 10 %);
  - un amancay → Amancay 99 %;
  - una mutisia → Mutisia 100 %.
  - La lenga es un error **del modelo**, no de la conversión: el `.keras` responde lo mismo. Es parte del 2,8 % de plantas conocidas que van a parar a "otra planta" (notebook 08).
- **Demo publicada** en `huggingface.co/spaces/lauvelazquez/nativa` como Space estático.
- Al probarla con una **planta de interior**, el modelo puede nombrar una especie con mucha confianza. La demo ahora avisa que solo conoce flora silvestre patagónica. La solución de fondo, calibrar el modelo, queda como trabajo futuro.

## Aprendizajes

- **Convertir no es gratis, pero se puede medir.** El criterio para float16 se fijó antes de mirar, y la comparación se hizo sobre la respuesta que ve la persona, no solo sobre los números.
- **Sin la comparación, un error de conversión habría pasado inadvertido.** El NaN de la primera conversión lo encontró un test, no la página.
- **Un servicio gratuito puede cambiar sus reglas.** El plan B (la demo estática) terminó siendo mejor: es gratis, más privada y adelanta la app móvil.
- **Probar con casos reales encuentra lo que los conjuntos de prueba no tienen.** Las plantas de interior no estaban en ningún conjunto, y el modelo responde con una seguridad que no merece.

## Mis notas

### Conceptos involucrados

- **Inferencia en el dispositivo (*on-device*):**
- **Cuantización (float16):**
- **Paridad entre implementaciones (Python y JavaScript):**

### Preguntas para reflexionar

1. ¿Qué diferencia práctica hay entre "la foto se procesa en un servidor" y "la foto no sale del dispositivo" para alguien que fotografía plantas en su campo?
2. ¿Por qué el criterio para elegir float16 se fijó antes de ver la comparación?
3. Tener dos copias de la regla (Python y JavaScript) es un riesgo. ¿Qué lo hace aceptable acá? ¿Cuándo dejaría de serlo?
