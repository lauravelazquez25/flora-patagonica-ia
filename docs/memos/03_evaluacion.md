# Memo · Etapa 3: evaluación

Notebook: [`03_evaluacion.ipynb`](../../notebooks/03_evaluacion.ipynb) · 10 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Qué hice

- Medí el modelo base en el conjunto de **prueba**, una sola vez.
- Armé la matriz de confusión y calculé precisión y sensibilidad por especie.

## Resultados

- **Exactitud en prueba:** 77,7 % (validación: 73,5 %).
- **Sensibilidad por especie** (qué parte de las fotos de cada especie reconoce):

| Peores | | Mejores | |
|---|---|---|---|
| Ñire | 50 % | Zapatito de la virgen | 100 % |
| Michay | 61 % | Neneo | 94 % |
| Calafate | 65 % | Mutisia | 92 % |
| Lenga | 68 % | Amancay | 89 % |
| | | Retama | 88 % |

- **Confusiones principales:**
  - ñire → lenga (25 %) y ñire → coihue (7 %);
  - lenga → coihue (13 %);
  - calafate → notro (7 %), la única confusión sin sentido botánico evidente.
- **El coihue "atrae" errores** de arrayán, lenga, michay, maqui y ñire: 4 de las 10 confusiones más frecuentes terminan en coihue.

## Decisiones

- Probar primero la **opción A**, mejorar el modelo (etapa 4). Dejar para después la **opción B**, responder "Nothofagus" cuando duda.

## Aprendizajes

- **El problema no es la cantidad de fotos.** La retama, con la menor cantidad, acierta 88 % porque es distintiva. Fallan las especies **parecidas entre sí**: dos *Nothofagus* y dos *Berberis*.
- La exactitud global (77,7 %) esconde diferencias enormes entre especies: hay que mirar por clase.

## Mis notas

### Conceptos involucrados

- **Precisión vs. sensibilidad:**
- **Matriz de confusión:**
- **Cobertura vs. exactitud (umbral):**
- **Por qué no se decide nada con el conjunto de prueba:**

### Preguntas para reflexionar

1. ¿La validación era un buen termómetro de la prueba?
2. ¿Le pediría a quien use la app que saque más de una foto?
