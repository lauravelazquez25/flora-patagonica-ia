# Memo · Etapa 1: datos

Notebook: [`01_datos.ipynb`](../../notebooks/01_datos.ipynb) · 4 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Qué hice

- Busqué las 15 especies en el catálogo de GBIF y conté cuántas observaciones de iNaturalist con grado de investigación hay en la Patagonia: Argentina y Chile, latitud −56° a −37°.
- Bajé las fotos en resolución media (~500 px) con un techo de 400 observaciones por especie.
- Dividí en entrenamiento, validación y prueba (70/15/15) **por observación**, no por foto.

## Resultados

- **Especie con más observaciones:** notro (2.160). **Con menos:** retama (309).
- Con el techo de 400, 14 especies quedan con 400 observaciones y la retama con 309.
- **Total:** 10.536 fotos descargadas, sin fallas.
- **Licencias:**

| Licencia | Fotos |
|---|---|
| CC BY-NC | 8.193 |
| CC BY | 1.889 |
| CC0 | 327 |
| CC BY-SA | 57 |
| CC BY-NC-SA | 48 |
| CC BY-NC-ND | 22 |

## Decisiones

- **La app será siempre gratuita y sin fines de lucro.** El 78 % de las fotos no admite uso comercial.
- **Se excluyen las 22 fotos ND** (sin obras derivadas), porque no está claro si entrenar un modelo con ellas cuenta como obra derivada. **Las BY-SA se mantienen.**
- **Fotos en zip:** leer 10.500 archivos desde Drive tardaba más de una hora. Ahora se guarda un `fotos.zip` en Drive y en cada sesión se descomprime en el disco local de Colab. La primera vez tardó 33 minutos y después tarda un par de minutos.

## Aprendizajes

- Las dos invasoras son las especies con **menos** fotos, aunque abundan en el terreno: la gente fotografía lo que le llama la atención, no lo que es común. Los datos de ciencia ciudadana tienen sesgos.
- La licencia de los datos condiciona el modelo de negocio de la app.

## Mis notas

### Conceptos involucrados

- **Grado de investigación (iNaturalist):**
- **Desbalance de clases:**
- **Conjuntos de entrenamiento, validación y prueba:**
- **Fuga de datos:**

### Preguntas para reflexionar

1. ¿Qué fotos "raras" encontré al mirar la muestra?
2. Si casi todas las fotos son de verano y de zonas turísticas, ¿qué le puede pasar a la app en invierno o en plena estepa?
