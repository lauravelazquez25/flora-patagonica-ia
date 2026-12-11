# Memo · Etapa 5d: umbrales para el modelo nuevo y alerta de invasora

Notebook: [`09_umbrales.ipynb`](../../notebooks/09_umbrales.ipynb) · 11 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Por qué

- En el [memo 07](07_otra_planta.md) adoptamos el modelo con la clase "otra planta", pero con los umbrales del modelo anterior (0,65 especie, 0,80 grupo). Un modelo nuevo reparte su confianza distinto: los umbrales hay que elegirlos de nuevo.
- Confundir una **nativa con una invasora** cuesta más que otros errores: puede terminar en arrancar una planta que había que proteger. Por eso la alerta de invasora pide más confianza.

## Qué hice

- **Umbrales de especie y grupo:** el mismo método del notebook 05, en validación (acierto especie ≥ 90 %, grupo ≥ 95 %), más una exigencia nueva: que las falsas alarmas con fotos de "otra planta" **no empeoren** respecto de los umbrales actuales.
- **Umbral de invasora:** un tercer umbral, mayor que el de especie. Si la más probable es rosa mosqueta o retama pero no lo alcanza, la app responde "no estoy segura". Se elige el más bajo que logra que la alerta acierte al menos el **97 %** de las veces en validación.
- La regla está en [`src/nativa/respuesta.py`](../../src/nativa/respuesta.py) (`umbral_invasora`, `evaluar_alerta_invasora`) y la app la usa desde `config_app.json`.
- Las 10 especies del examen del notebook 07 **no se usan para elegir nada**: se informan solo como control.

## Resultados (2026-12-11)

### Validación: umbrales de especie y grupo

| | Actuales (0,65 / 0,80) | Nuevos (0,65 / 0,85) |
|---|---|---|
| Responde especie | 71,7 % | 71,7 % |
| Responde grupo | 4,6 % | 3,7 % |
| No estoy segura | 21,0 % | 21,9 % |
| Acierto especie | 91,2 % | 91,2 % |
| Acierto grupo | **94,3 %** (no cumple ≥ 95 %) | 96,4 % |
| Útiles y correctas | 69,8 % | 69,0 % |
| Falsas alarmas "otra planta" | 20,1 % | 19,8 % |

- El umbral de especie quedó igual. El de grupo subió porque, con el modelo nuevo, 0,80 **ya no cumplía** la exigencia de 95 %. El medio punto de útiles que se pierde es el costo de mantener la regla.

### Validación: alerta de invasora

| Umbral invasora | Alertas | Alertas falsas | Precisión | Detección |
|---|---|---|---|---|
| 0,65 (= especie) | 152 | 16 | 89,5 % | 71,6 % |
| **0,86** | 115 | 3 | 97,4 % | 58,9 % |

- **Alertas falsas antes:** calafate (3), notro (2), michay (2), coihue, lenga, retama, rosa mosqueta, paramela, taique, avellano, botellita, caña colihue.
- **Después:** solo avellano, botellita y caña colihue (nativas de "otra planta"). **Ninguna especie de la lista recibe una alerta falsa.**
- 2 de las 16 alertas falsas eran una invasora confundida con la otra (retama ↔ rosa mosqueta): error casi inofensivo, así que la precisión medida es conservadora.

### Prueba (una sola vez) y control

| | Actuales | Nuevos |
|---|---|---|
| Útiles y correctas (prueba) | 72,6 % | 70,7 % |
| Acierto especie / grupo (prueba) | 94,3 % / 95,5 % | 94,3 % / 96,2 % |
| No estoy segura (prueba) | 20,3 % | 22,3 % |
| Precisión alerta invasora (prueba) | 94,8 % | 97,7 % |
| Detección invasoras (prueba) | 75,5 % | 66,7 % |
| Falsas alarmas "otra planta" (prueba) | 17,7 % | 15,6 % |
| Falsas alarmas, examen 07 (control) | 17,5 % | 15,0 % |
| Alertas de invasora falsas, examen 07 (control) | 3,3 % | 1,4 % |

## Decisión (2026-12-11)

**Guardamos los umbrales nuevos en la app** (especie 0,65, grupo 0,85, invasora 0,86) con `GUARDAR_EN_LA_APP = True`. Queda copia en `config_app_otra_umbrales_viejos.json`. Razón: ninguna especie de la lista recibe alertas falsas de invasora, y el costo en detección se amortigua porque la invasora aparece entre las 3 opciones. Idea a futuro: un "modo control" con umbral más bajo para quien pueda confirmar en el campo.

## Aprendizajes

- **Un modelo nuevo puede romper una regla vieja sin que se note:** los umbrales del modelo anterior dejaban el acierto de grupo en 94,3 %, debajo de lo que habíamos decidido.
- **Precisión vs. detección es un dilema de diseño, no técnico.** Pedir más confianza a la alerta protege a las nativas y cuesta unas 9 de cada 100 invasoras detectadas, que pasan a "no estoy segura" con la invasora en el top-3.
- **Me equivoqué en una predicción:** esperaba más falsas alarmas con especies nunca vistas que con "otra planta" de validación, y fue al revés (17,5 % vs. 20,1 %). Posibles causas: "otra planta" incluye a propósito especies parecidas a las de la lista, y las muestras son chicas.
- **Sin umbral propio, la detección ya era 72-75 %:** 1 de cada 4 invasoras no se reconoce por razones que no son el umbral. Queda para investigar.

## Mis notas

### Conceptos involucrados

- **Precisión vs. detección (*precision* / *recall*):**
- **Costos de error distintos:**
- **Por qué no se ajusta mirando el examen:**

### Preguntas para reflexionar

1. ¿Te parece bien el 97 %? ¿Lo cambiarías para una app de educación ambiental? ¿Y para una brigada de control de invasoras?
2. ¿Podría la app tener dos modos con umbrales distintos?
