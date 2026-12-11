# Memo · Etapa 2: modelo base

Notebook: [`02_modelo_base.ipynb`](../../notebooks/02_modelo_base.ipynb) · 4 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Qué hice

- Partí de **EfficientNetV2-B0** preentrenada en ImageNet y le agregué una capa nueva de 15 salidas: *transfer learning*.
- Usé aumento de datos (volteo, rotación, zoom y contraste), Dropout 0,2 y pesos por clase para compensar el desbalance.
- Entrené en dos etapas:
  - primero solo la capa nueva (Adam, tasa 1e-3);
  - después un ajuste fino de las últimas 40 capas (Adam, 1e-5), con BatchNorm congelado.
- *Early stopping* con paciencia 3 y semilla 42.

## Resultados (validación)

| | Exactitud | Top-3 |
|---|---|---|
| Modelo base (con ajuste fino) | 73,5 % | 90,6 % |

- Al azar, con 15 especies, se acertaría el 7 %.
- Se ve un **sobreajuste leve** desde la época ~15: entrenamiento 78 % contra validación 74 %.
- Con la semilla fija, dos corridas dan resultados idénticos.

## Decisiones

- No tocar nada todavía. Primero **diagnosticar dónde falla** (etapa 3) y recién después mejorar.

## Aprendizajes

- La primera foto de prueba (ñire al 72,8 %, con lenga como segunda opción) ya anticipaba el problema principal del proyecto: los *Nothofagus* se parecen entre sí.
- Una sola foto no dice nada. Hace falta mirar el conjunto completo.

## Mis notas

### Conceptos involucrados

- **Transfer learning:**
- **Capas congeladas / entrenables:**
- **Aumento de datos:**
- **Dropout:**
- **Pesos por clase:**
- **Sobreajuste:**
- **Ajuste fino (fine-tuning):**

### Preguntas para reflexionar

1. ¿Qué exactitud esperaba antes de ver el resultado?
2. El modelo siempre elige una de las 15 especies, aunque la foto sea de otra cosa. ¿Qué problema trae eso en una app real? *(Spoiler: lo medimos en la etapa 5b.)*
