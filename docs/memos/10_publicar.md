# Memo · Etapa 5e: publicar el modelo y la demo en Hugging Face

Notebook: [`10_publicar.ipynb`](../../notebooks/10_publicar.ipynb) · 11 de diciembre de 2026

## Por qué

- El modelo vivía en Drive y la demo duraba lo que una sesión de Colab. Para que otras personas lo usen y lo revisen, hace falta un lugar público y permanente.
- Hugging Face es gratis para esto, a diferencia de Cloud Run, que cobra.

## Qué hice

- **Repo del modelo** (`lauvelazquez/nativa-flora-patagonica`): pesos, `config_app.json`, `especies.csv`, una **ficha del modelo** (qué hace, datos, resultados, limitaciones, usos previstos y no previstos, licencia) y `atribuciones.csv` con autor, licencia y enlace de cada foto usada.
- **Space** (`lauvelazquez/nativa`): planeado con Gradio; ver Resultados.
- El Space de Gradio iba a fijar las **mismas versiones** de Python, TensorFlow, Keras y Gradio del Colab (esa parte se retiró del notebook 10).
- **Control de coherencia:** el notebook responde tres fotos antes de publicar; la demo publicada tiene que responder lo mismo.
- Nada se publica sin cambiar `PUBLICAR_MODELO` / `PUBLICAR_SPACE` a `True`.

## Decisiones (2026-12-11)

- **Licencia del modelo: CC BY-NC-SA 4.0.** La gran mayoría de las fotos tiene licencia no comercial (NC). "SA" pide que las versiones derivadas se compartan igual.
  - Salvedad: si un modelo es "obra derivada" de sus fotos es una pregunta legal abierta, y las fotos CC BY-SA piden una condición que no coincide exactamente con NC-SA. Se eligió no reentrenar sin ellas.
  - Los números cambian según qué fotos se cuenten: en la tabla original de 15 especies había 57 BY-SA (0,5 %). Sumando las fotos extra de entrenamiento y las de "otra planta", la ficha cuenta 108 BY-SA. Por eso la ficha **calcula** los porcentajes a partir de las fotos usadas, en lugar de escribirlos a mano.
- **Código: MIT**, como el resto del repositorio.
- **Token:** tipo *Write*, guardado como secreto de Colab (`HF_TOKEN`), nunca en el notebook.
- **Modelo y demo separados:** el modelo es el resultado (con licencia, métricas y créditos); la demo es una forma de usarlo. La app móvil va a bajar el modelo del mismo repo.

## Resultados

- **Modelo publicado** (2026-12-11): `lauvelazquez/nativa-flora-patagonica`. Antes de publicar se revisó la ficha. Así se encontró que el 0,5 % de fotos CC BY-SA estaba escrito a mano y no coincidía con la tabla (108 fotos, 0,7 %). Ahora la ficha calcula esos porcentajes (PR 26).
- **Demo con Gradio: no se pudo publicar.** Hugging Face respondió *402 Payment Required*: desde fines de septiembre de 2026, las cuentas gratuitas tienen cuota 0 para Spaces de Gradio y Docker en CPU básica. Los Spaces estáticos siguen gratis.
- Decisión (Laura, 2026-12-11): no pagar PRO. La demo se rehízo para que el modelo corra **en el navegador** con LiteRT.js (memo 11).

## Aprendizajes

_Pendiente._
