# 🔥 PyTorch · Inferencia y probabilidades

[🏠 Exercise 02](README.md) ·
[🐍 Python](Python.md) ·
[📚 Índice de Ship it](../README.md#exercise-02--inference-cli)

## Preparar el modelo para inferencia

`load_checkpoint` construye la arquitectura y restaura los tensores. Llamar a
`model.eval()` cambia los módulos que tienen comportamiento distinto durante
entrenamiento y evaluación. Este MLP no tiene Dropout, pero el modo de
evaluación es el patrón correcto para el CLI.

`torch.no_grad()` evita calcular y almacenar gradientes que no necesitamos
para hacer una predicción.

## De logits a una clase

El forward devuelve tres logits: una puntuación sin normalizar para cada
clase. `torch.softmax(..., dim=1)` los convierte en valores positivos cuya
suma es uno por muestra. `argmax` selecciona el índice con mayor probabilidad.

El programa imprime esa clase y el valor de probabilidad correspondiente.
Una probabilidad alta no es por sí misma una garantía de calibración.

## Forma de la muestra

El archivo contiene un tensor `[2]`, es decir, dos características de una
muestra. `unsqueeze(0)` añade la dimensión de batch y produce `[1, 2]`, que es
la forma que recibe el clasificador. Se elimina esa dimensión al seleccionar
la primera predicción.

---

[⬆️ Exercise 02](README.md) ·
[🐍 Guía de Python](Python.md) ·
[🏠 Ship it](../README.md#arriba)
