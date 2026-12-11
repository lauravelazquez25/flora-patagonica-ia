# Memo · Etapa 4: mejoras

Notebook: [`04_mejoras.ipynb`](../../notebooks/04_mejoras.ipynb) · 10 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Qué hice

Probé dos hipótesis con **experimentos controlados**, cambiando una sola variable a la vez y con la misma semilla:

| Experimento | Fotos de entrenamiento | Resolución |
|---|---|---|
| base | originales | 224 px |
| mas_fotos | + hasta 1.000 observaciones de ñire, lenga, michay y calafate | 224 px |
| resolucion | originales | 300 px |
| ambas | + ampliadas | 300 px |

Las fotos nuevas se sumaron **solo a entrenamiento**. Validación y prueba no cambiaron entre experimentos, para poder compararlos.

## Resultados en validación

| Experimento | Exactitud | Top-3 | Ñire | Michay | Precisión coihue |
|---|---|---|---|---|---|
| base | 73,5 % | 90,6 % | 39,8 % | 57,6 % | 50,9 % |
| mas_fotos | 75,2 % | 91,3 % | 43,2 % | 51,5 % | 52,4 % |
| resolucion | 77,8 % | 92,5 % | 54,2 % | 63,6 % | 59,3 % |
| ambas | **78,3 %** | **93,2 %** | **60,2 %** | 58,6 % | **59,5 %** |

## Ganador y examen final (prueba, una sola vez)

- **Ganador elegido con validación: `ambas`.**
- **Exactitud en prueba:** 77,7 % → **82,3 %**.
- **Por especie (prueba):** ñire 50 → 61 %, calafate 65 → 76 %, michay 61 → 67 %, lenga 68 → 63 %.
- **Ñire leído como lenga:** 25 → 17 %. Pero **lenga leída como ñire: 8 → 18 %.** La confusión se volvió simétrica y su total no bajó.

## Aprendizajes

- **La resolución ayudó mucho más que los datos.** Confirma la hipótesis de que "falta detalle" para distinguir hojas parecidas.
- **Más datos empeoró el michay las dos veces.** Es un patrón, no ruido, y queda pendiente investigar por qué.
- **Mirar la prueba antes de tiempo es tentador.** Después del primer experimento miré la prueba: un error de proceso. El ganador se elige solo con validación.
- La confusión ñire–lenga parece un techo con una sola foto. Eso justifica la opción B.

## Mis notas

### Conceptos involucrados

- **Experimento controlado (una variable a la vez):**
- **Por qué validación y prueba no pueden cambiar entre experimentos:**
- **Costo de la resolución (crece con el cuadrado del lado):**

### Preguntas para reflexionar

1. ¿Cómo pesar la mejora contra el tamaño y la velocidad en el celular?
2. ¿Por qué más fotos de michay lo empeoran?
