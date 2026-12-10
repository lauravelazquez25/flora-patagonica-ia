# Bitácora · Plantas fuera de la lista y clase "otra planta"

> Completá esta bitácora con `notebooks/07_fuera_de_lista.ipynb` y `notebooks/08_otra_planta.ipynb`.

## El problema (notebook 07)

Con el modelo `ambas` y los umbrales 0,65 / 0,80, la app nombró una especie o un grupo en el **46 %** de las fotos de 10 especies que no conoce. Para bajar a 15 % había que subir el umbral a 0,95, y las respuestas útiles caían de 76 % a 58 %. Las confianzas de conocidas y desconocidas se superponen.

Confusiones más frecuentes:

-

## La solución probada (notebook 08)

- Especies de "otra planta": __ (fotos: __)
- Especies del examen (nunca vistas): las 10 del notebook 07

| | ambas | otra |
|---|---|---|
| Falsas alarmas (desconocidas) | | |
| "No la conozco" (desconocidas) | — | |
| Útiles y correctas (prueba, 15 conocidas) | | |
| Conocidas enviadas a "otra" (validación) | 0 | |

## Conceptos nuevos

- **Conjunto cerrado vs. conjunto abierto:**
- **Por qué el examen usa especies que el modelo nunca vio (y tampoco sus géneros):**
- **Atajos (*shortcuts*): color y fondo:**

## Preguntas para reflexionar

1. ¿Qué especie conocida pagó más el costo de la clase nueva? ¿Por qué?
2. ¿El examen es justo? ¿Qué pasaría con plantas de otra región?
3. ¿Usarías el modelo nuevo en la app?
