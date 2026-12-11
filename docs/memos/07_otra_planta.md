# Memo · Etapas 5b y 5c: plantas que la app no conoce

Notebooks: [`07_fuera_de_lista.ipynb`](../../notebooks/07_fuera_de_lista.ipynb) y [`08_otra_planta.ipynb`](../../notebooks/08_otra_planta.ipynb) · 10 y 11 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## El problema: conjunto cerrado (notebook 07)

El modelo reparte siempre el 100 % de la probabilidad entre sus 15 especies: no tiene la opción "ninguna de estas". Para medirlo, bajamos 40 fotos de cada una de **10 especies que no están en la lista**. Las elegimos difíciles, y la mitad son nativas: chilco, ciprés de la cordillera, laura, maitén, parrilla, mata negra, lupino, dedalera, diente de león y pino oregón. Para estas fotos, la única respuesta correcta es "no estoy segura".

## Resultados (modelo `ambas`, umbrales 0,65 / 0,80)

- **Falsas alarmas: 46 %.** La app nombró una especie o un género en casi la mitad de las fotos desconocidas.
- **Por especie:**
  - diente de león 60 %, parrilla 58 %, dedalera 55 %;
  - chilco 52 %, pino oregón 52 %, maitén 40 %;
  - ciprés 38 %, lupino 35 %, mata negra 28 %.
  - La laura no aparece en los resultados (falta verificar por qué).
- **Confusiones más frecuentes (fotos):**
  - dedalera → rosa mosqueta 🚩 (16);
  - parrilla → lenga (16) y pino oregón → lenga (15);
  - diente de león → amancay (12) y chilco → notro (12).
- **"Invasora" para una nativa:** chilco → rosa mosqueta en 3 fotos. Es el error más caro.
- **Confianza ≥ 0,90:** 57 % de las fotos de prueba conocidas, pero también 15 % de las desconocidas. Las dos distribuciones se superponen.
- **Subir el umbral no alcanza:**

| Umbral especie | Útiles y correctas (15 conocidas) | Falsas alarmas (desconocidas) |
|---|---|---|
| 0,50 | 79 % | 67 % |
| 0,65 (actual) | 76 % | 46 % |
| 0,80 | 72 % | 32 % |
| 0,90 | 65 % | 22 % |
| 0,95 | 58 % | 15 % |
| 0,98 | 48 % | 8 % |

## Aprendizajes

- **Atajos (*shortcuts*):** el modelo aprendió atajos de color, no especies:
  - amarillo con pétalos → amancay;
  - flor rosada → rosa mosqueta;
  - flor roja → notro.
- **Lenga funciona como "cajón de sastre":** lo verde con fondo de bosque termina en lenga (hipótesis por verificar).
- **Mi predicción falló a medias.** Acerté que el umbral no alcanzaba, pero no qué especies confundirían más: apostaba por chilco y maitén, y el peor fue el diente de león.

## La solución: clase "otra planta" (notebook 08)

- **Decisión:** entrenar una clase 16, "Otra planta", con unas 60 especies patagónicas que no están en la lista: nativas de bosque y estepa, y exóticas.
- **El examen tiene que ser de verdad:** las 10 especies del notebook 07 **no se usan para entrenar**, y tampoco sus géneros.
- **Quedan afuera otros *Nothofagus* y *Berberis*:** "es un Nothofagus" sería una respuesta correcta para un guindo.
- Si el modelo elige "otra planta", la app responde **"No la conozco"**.

### Resultados (2026-12-11)

| | ambas | otra |
|---|---|---|
| Falsas alarmas (desconocidas, examen) | 46,4 % | **17,5 %** |
| "No la conozco" (desconocidas, examen) | — | **49,7 %** |
| Útiles y correctas (prueba, 15 conocidas) | 76,0 % | 72,6 % |
| Acierto al nombrar especie (prueba) | 93,1 % | 94,3 % |
| Exactitud en validación (15 conocidas) | 78,3 % | 77,2 % |
| Conocidas enviadas a "otra" (validación) | 0 | 2,7 % |
| "No estoy segura" (validación) | 18,8 % | 21,0 % |

- **Falsas alarmas por especie desconocida:** parrilla 42 %, maitén 28 %, dedalera 20 %, chilco 15 %, pino oregón 15 %, ciprés 12 %, diente de león 12 %, mata negra 8 %, lupino 5 %.
- **Conocidas que el modelo manda a "otra" (validación):** retama 8 %, maqui 5 %, neneo 5 %, arrayán 4 %, coihue 3 %, lenga 3 %, el resto ≤ 2 % (calafate y zapatito 0 %).
- **Generaliza:** reconoce como "otra" el 55 % de las fotos "otra planta" de validación y el 50 % de las especies del examen, que nunca vio. La diferencia es chica.

### Qué aprendimos

- **El costo es mucho menor que subir el umbral.** Para bajar las falsas alarmas a un nivel parecido (~15 %) subiendo el umbral a 0,95, las respuestas útiles caían de 76 % a 58 % (−18 puntos). Con la clase nueva caen a 72,6 % (−3,4 puntos).
- **El modelo se volvió más prudente en general:** sube un poco "no estoy segura" y sube el acierto cuando nombra especie.
- **Retama paga el costo mayor (8 %).** Importa porque es invasora: una retama que la app no reconoce es una alerta perdida.
- **El examen ya se usó una vez para decidir.** Si se ajusta algo más mirando estas 10 especies, dejan de ser un examen limpio. Para ajustes futuros hace falta un conjunto nuevo de especies desconocidas.
- **Falta medir:** si alguna desconocida nativa (chilco, maitén) todavía recibe la respuesta "invasora".
### Decisión (2026-12-11)

**Adoptamos el modelo con "otra planta" en la app.** Se activa en el notebook 08 con `USAR_EN_LA_APP = True` (queda copia de la configuración anterior en `config_app_ambas.json`). Próximo paso: reelegir los umbrales en validación para este modelo y pedir más confianza antes de la alerta de invasora.

## Mis notas

### Conceptos involucrados

- **Conjunto cerrado vs. conjunto abierto:**
- **Por qué el examen usa especies que el modelo nunca vio, y tampoco sus géneros:**
- **Atajos (*shortcuts*): color y fondo:**

### Preguntas para reflexionar

1. ¿Qué especie conocida pagó más el costo de la clase nueva? ¿Por qué?
2. ¿El examen es justo? ¿Qué pasaría con plantas de otra región?
3. ¿Usaría el modelo nuevo en la app?
