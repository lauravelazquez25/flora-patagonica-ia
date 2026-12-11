# Bitácora · Etapa 5a: prototipo web

Notebook: [`06_prototipo.ipynb`](../../notebooks/06_prototipo.ipynb) · 10 de diciembre de 2026

> Las secciones de hechos (qué se hizo, decisiones, resultados y aprendizajes) registran lo que pasó en el proyecto. La sección **"Mis notas"** es para completar con mis palabras.

## Qué hice

- Armé una página web con **Gradio** ([`app/app.py`](../../app/app.py)). Se sube o se saca una foto y responde especie, género o "no estoy segura", con las 3 más probables.
- La página muestra el nombre científico y el ambiente de cada especie. Si es invasora, agrega una alerta: *"confirmá antes de arrancarla"*.
- La app **no tiene umbrales propios**: lee `config_app.json` y usa `src/respuesta.py`, así que responde exactamente lo que se midió.
- El enlace público temporal de Gradio permite probarla desde el celular. Dura hasta una semana y se corta al cerrar Colab.

## Primeras pruebas con fotos propias

| Qué fotografié | Respuesta de la app | Confianza | ¿Correcta? |
|---|---|---|---|
| Amancay (flor) | Amancay | 100 % | ✅ |
| Mutisia (casi solo hojas y zarcillos) | Mutisia | 99 % | ✅ |

## Aprendizajes

- Dos aciertos son una anécdota, no una evidencia. Además son dos de las especies más fáciles (89 % y 92 % en la matriz de confusión).
- La mutisia reconocida casi sin flor sugiere que el modelo aprendió algo de las hojas.
- Una confianza de 100 % no es una garantía.
- La prueba más importante es mostrarle **algo que no está en la lista**. Eso llevó a la etapa 5b ([bitácora 07](07_otra_planta.md)).

## Mis notas

### Más pruebas

| # | Qué fotografié | Especie real | Respuesta | Nivel | Confianza | ¿Correcta? |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |

### Comparación con Seek

Ver la tarea en [`docs/trabajos_relacionados.md`](../trabajos_relacionados.md).

### Preguntas para reflexionar

1. ¿Las respuestas se entienden sin saber de ML? ¿Qué texto cambiaría?
2. ¿A quién le mostraría el prototipo primero, y qué le preguntaría?
