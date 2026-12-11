# Memo · Etapa 5d: umbrales para el modelo nuevo y alerta de invasora

Notebook: [`09_umbrales.ipynb`](../../notebooks/09_umbrales.ipynb) · 11 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Por qué

- En el [memo 07](07_otra_planta.md) adoptamos el modelo con la clase "otra planta", pero con los umbrales del modelo anterior (0,65 especie, 0,80 grupo). Un modelo nuevo reparte su confianza distinto: los umbrales hay que elegirlos de nuevo.
- Confundir una **nativa con una invasora** cuesta más que otros errores: puede terminar en arrancar una planta que había que proteger. Por eso la alerta de invasora pide más confianza.

## Qué hice

- **Umbrales de especie y grupo:** el mismo método del notebook 05, en validación (acierto especie ≥ 90 %, grupo ≥ 95 %), más una exigencia nueva: que las falsas alarmas con fotos de "otra planta" **no empeoren** respecto de los umbrales actuales.
- **Umbral de invasora:** un tercer umbral, mayor que el de especie. Si la más probable es rosa mosqueta o retama pero no lo alcanza, la app responde "no estoy segura". Se elige el más bajo que logra que la alerta acierte al menos el **97 %** de las veces en validación.
- La regla está en [`src/respuesta.py`](../../src/respuesta.py) (`umbral_invasora`, `evaluar_alerta_invasora`) y la app la usa desde `config_app.json`.
- Las 10 especies del examen del notebook 07 **no se usan para elegir nada**: se informan solo como control.

## Resultados

| | Umbrales actuales | Umbrales nuevos |
|---|---|---|
| Umbral especie / grupo / invasora | 0,65 / 0,80 / — | *(pendiente)* |
| Útiles y correctas (prueba) | *(pendiente)* | *(pendiente)* |
| Precisión de la alerta de invasora (prueba) | *(pendiente)* | *(pendiente)* |
| Detección de invasoras (prueba) | *(pendiente)* | *(pendiente)* |
| Falsas alarmas, examen 07 (control) | 17,5 % | *(pendiente)* |

## Mis notas

### Conceptos involucrados

- **Precisión vs. detección (*precision* / *recall*):**
- **Costos de error distintos:**
- **Por qué no se ajusta mirando el examen:**

### Preguntas para reflexionar

1. ¿Te parece bien el 97 %? ¿Lo cambiarías para una app de educación ambiental? ¿Y para una brigada de control de invasoras?
2. ¿Podría la app tener dos modos con umbrales distintos?
