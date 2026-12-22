# 🐍 Python · Leer `finetune.py`

[🏠 Exercise 01](README.md) ·
[🔥 PyTorch](PyTorch.md) ·
[📚 Índice de Ship it](../README.md#exercise-01--fine-tune)

## La tarea en funciones

`make_source_task()` genera datos de una primera tarea y devuelve
`(inputs, labels)`. `main()` recibe esos objetos, construye un modelo y los
pasa a `train_model`. Después crea los datos objetivo, separa entrenamiento y
test, y llama a `accuracy` en ambos momentos.

Este recorrido evita una función monolítica y permite leer por separado el
origen de datos, el entrenamiento y la evaluación.

## Separar entrenamiento y test

```python
train_inputs, test_inputs = target_inputs[:480], target_inputs[480:]
```

El primer slice termina antes del índice 480 y el segundo empieza ahí. Las
etiquetas usan exactamente el mismo corte para conservar el emparejamiento
entre cada ejemplo y su clase.

Se calcula accuracy sobre `test_inputs`, que no se entrega a
`train_model`. Así la medición no es simplemente la respuesta sobre los
mismos ejemplos con los que se actualizaron los parámetros.

## Variables locales y semilla

`model`, `source_inputs`, `train_inputs` y `before` son nombres locales de
`main`; no hay un modelo oculto global. `torch.manual_seed(42)` fija el
generador aleatorio para que los datos y la inicialización sean repetibles.

---

[⬆️ Exercise 01](README.md) ·
[🔥 Guía de PyTorch](PyTorch.md) ·
[🏠 Ship it](../README.md#arriba)
