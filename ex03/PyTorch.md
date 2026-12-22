# 🔥 PyTorch · Métricas, parámetros y latencia

[🏠 Exercise 03](README.md) ·
[🐍 Python](Python.md) ·
[📚 Índice de Ship it](../README.md#exercise-03--metrics-and-size)

## Accuracy en datos de test

`accuracy` cambia el modelo a evaluación, ejecuta el forward dentro de
`torch.no_grad()` y compara `argmax(dim=1)` con las etiquetas. El test se
genera después de cambiar la semilla, de modo que los puntos no son los mismos
que el lote que creó el checkpoint.

La accuracy es la fracción de aciertos, entre 0 y 1. Resume rendimiento, pero
no mide calibración, latencia ni coste de almacenamiento.

## Recuento de parámetros

Los parámetros son tensores registrados por el módulo, como pesos y biases.
Sumar `numel()` cuenta cuántos valores escalares hay que guardar y, en general,
cuántos valores aprende la red.

## Latencia media

En CPU la llamada al reloj y la preparación también cuestan tiempo; por eso se
promedian 100 inferencias en vez de concluir a partir de una sola. La función
usa una sola muestra por pasada y devuelve milisegundos por muestra.

En GPU se necesitaría sincronizar el dispositivo antes de detener el reloj,
porque muchas operaciones se ejecutan de forma asíncrona. Este ejercicio
fuerza el modelo a CPU para que el método sea sencillo y comparable.

---

[⬆️ Exercise 03](README.md) ·
[🐍 Guía de Python](Python.md) ·
[🏠 Ship it](../README.md#arriba)
