# 🐍 Python · Medición del tiempo y el tamaño

[🏠 Exercise 03](README.md) ·
[🔥 PyTorch](PyTorch.md) ·
[📚 Índice de Ship it](../README.md#exercise-03--metrics-and-size)

## Contar parámetros

`model.parameters()` recorre los tensores de parámetros. Cada tensor tiene
`numel()` elementos; `sum(...)` acumula sus cantidades para obtener el total.
El código cuenta todos los parámetros, sean entrenables o no.

## Tamaño en disco

`Path.stat()` devuelve metadatos del archivo y `st_size` es el número de
bytes. Se divide por `1_000_000` para expresarlo en megabytes decimales. La
unidad se declara en el texto de salida, en vez de dejar un número ambiguo.

## Cronometrar una muestra

`time.perf_counter()` está diseñado para medir duraciones. El programa guarda
el instante inicial, ejecuta una cantidad conocida de forwards y resta el
instante final. Divide por el número de forwards para obtener tiempo medio
por muestra.

Las diez ejecuciones de calentamiento ocurren antes de iniciar el reloj y no
se cuentan en el resultado. Los parámetros `repetitions` y los tensores son
argumentos locales, por lo que se puede probar la función con otros tamaños.

---

[⬆️ Exercise 03](README.md) ·
[🔥 Guía de PyTorch](PyTorch.md) ·
[🏠 Ship it](../README.md#arriba)
