# Memo · Etapa 4B: respuesta por especie, género o "no estoy segura"

Notebook: [`05_respuesta.ipynb`](../../notebooks/05_respuesta.ipynb) · 10 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Por qué

Con el modelo `ambas`, la confusión ñire↔lenga se volvió simétrica (17 % y 18 %) y su total no bajó. Con una sola foto, quizá sea un techo. Una persona botánica, frente a una foto dudosa, diría "es un *Nothofagus*": le enseñamos a la app a hacer lo mismo.

## La regla (`src/nativa/respuesta.py`)

1. Si la especie más probable supera el **umbral de especie**, nombra la especie.
2. Si no, pero pertenece a un grupo (*Nothofagus*: lenga, ñire, coihue; *Berberis*: calafate, michay) y la suma del grupo supera el **umbral de grupo**, nombra el género.
3. Si no, responde "No estoy segura" y muestra las 3 más probables.

## Umbrales elegidos (con validación)

- **Umbral especie: 0,65 · Umbral grupo: 0,80.**
- **Exigencias:** acierto especie ≥ 90 %, acierto grupo ≥ 95 %.

## Resultados en prueba

| | Sin grupos | Con grupos |
|---|---|---|
| Responde especie | 77,0 % | 77,0 % |
| Responde grupo | — | 4,6 % |
| No estoy segura | 23,0 % | 18,5 % |
| Acierto especie | 93,1 % | 93,1 % |
| Acierto grupo | — | 95,9 % |
| Top-3 cuando duda | 82,9 % | 80,0 % |
| **Respuestas útiles y correctas** | **71,6 %** | **76,0 %** |

## Aprendizajes

- Los grupos suman **+4,4 puntos** de respuestas útiles **sin perder acierto** al nombrar especie.
- La ganancia está casi toda en lenga y ñire, justo donde se predijo.
- **Calibración:** un michay fue leído como coihue con 91 % de confianza. Ese error cruza géneros y ningún grupo lo rescata. La confianza del modelo no siempre es "honesta".
- La métrica correcta depende del uso. Una app que dice "no sé" a todo nunca se equivoca, pero no sirve.

## Mis notas

### Conceptos involucrados

- **Clasificación jerárquica (especie / género):**
- **Cobertura vs. acierto:**
- **Calibración:**

### Preguntas para reflexionar

1. ¿Las exigencias de 90 % y 95 % son razonables? ¿Las cambiaría para educación ambiental? ¿Y para control de invasoras?
2. ¿Qué otro grupo agregaría? ¿Hay alguno sin sentido botánico?
