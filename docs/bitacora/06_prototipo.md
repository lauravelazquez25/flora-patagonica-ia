# Bitácora · Etapa 5: prototipo web

> Completá esta bitácora mientras usás `notebooks/06_prototipo.ipynb`.

## Qué armamos

- Página web con Gradio (`app/app.py`) que usa el modelo `ambas`, `config_app.json` y la regla de `src/respuesta.py`.
- Enlace público temporal (72 h) para probar desde el celular.

## Pruebas con fotos nuevas

| # | Qué fotografié | Especie real | Respuesta de la app | Nivel (especie / grupo / no sé) | Confianza | ¿Correcta? |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |

## Plantas que NO están en la lista

¿Qué contestó la app? ¿Con cuánta confianza? ¿Alguna vez dijo "no estoy segura"?

-

## Conceptos nuevos

- **Prototipo:**
- **Problema de conjunto cerrado:**
- **Diferencia entre las fotos de iNaturalist y las mías:**

## Preguntas para reflexionar

1. ¿Las respuestas se entienden sin saber de ML? ¿Qué texto cambiaría?
2. Después de probar plantas fuera de la lista: ¿la app necesita una clase "otra cosa" antes de la versión móvil?
3. ¿A quién le mostraría el prototipo primero, y qué le preguntaría?

## Plantas fuera de la lista, medido (`notebooks/07_fuera_de_lista.ipynb`)

- Falsas alarmas en total (nombra especie o grupo): __ %
- Especie de afuera que más confunde, y con cuál: 
- ¿Alguna nativa recibió "invasora"? ¿Cuántas veces?: 
- Confianza ≥ 0,90: prueba __ % · fuera de la lista __ %
- Camino elegido (regla actual / subir umbral / clase "otra planta") y por qué:
