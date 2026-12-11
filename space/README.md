---
title: Nativa · flora patagónica
emoji: 🌱
colorFrom: green
colorTo: yellow
sdk: gradio
sdk_version: __GRADIO__
python_version: "__PYTHON__"
app_file: app.py
pinned: false
license: mit
short_description: Reconocé plantas nativas de la Patagonia con una foto
models:
  - __REPO_MODELO__
---

# 🌱 Nativa · flora patagónica

Subí o sacá una foto y Nativa intenta decirte qué planta es. Conoce **15 especies** del bosque andino y la estepa patagónica.

- Si duda entre especies muy parecidas, contesta el **género** (por ejemplo, *Nothofagus*).
- Si no está segura, muestra las **3 opciones más probables**.
- Si la planta no se parece a ninguna de las que aprendió, contesta **"no la conozco"**.
- Antes de decir que una planta es **invasora** (rosa mosqueta, retama), pide más confianza que para las demás.

⚠️ **Es una ayuda, no un veredicto.** Antes de arrancar o reportar una planta, confirmá la identificación.

**Privacidad:** la demo usa tu foto solo para responder: no la guarda en ninguna base de datos ni la comparte. Mientras la procesa, queda unos momentos en el servidor de Hugging Face. Igual, mejor no subir fotos con personas o datos privados.

- Modelo, resultados y limitaciones: [__REPO_MODELO__](https://huggingface.co/__REPO_MODELO__)
- Código, notebooks y memos: [github.com/lauravelazquez25/flora-patagonica-ia](https://github.com/lauravelazquez25/flora-patagonica-ia)

Proyecto gratuito y sin fines de lucro. El código de esta demo tiene licencia MIT; el modelo, CC BY-NC-SA 4.0.
