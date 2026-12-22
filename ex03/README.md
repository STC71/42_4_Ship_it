# 🔍 Exercise 03 · Metrics and size

[🏠 Ship it](../README.md#exercise-03--metrics-and-size) ·
[🐍 Python](../Python.md#medición-del-tiempo-y-el-tamaño) ·
[🔥 PyTorch](../PyTorch.md#métricas-parámetros-y-latencia)

## 🎯 Objetivo

Informar de varias dimensiones operativas del modelo: calidad, complejidad,
peso en disco y coste aproximado de inferencia.

## 🧩 El recorrido

[`report.py`](report.py) carga el checkpoint compartido y genera otro conjunto
de test. Cuenta los parámetros, lee el tamaño del archivo y promedia la
latencia de 100 inferencias sobre una muestra después de calentar el modelo.

La latencia depende de la máquina; lo importante es usar un reloj monotónico,
medir suficientes ejecuciones y reportar milisegundos por muestra.

## ▶️ Ejecutar

```bash
python3 ex00/checkpoint.py
python3 ex03/report.py
```

## ✅ Preguntas de defensa

1. ¿Cómo se cuentan parámetros entrenables?
2. ¿En qué unidad se expresa el tamaño?
3. ¿Por qué se calienta antes de medir?
4. ¿Qué factores hacen que la latencia varíe entre máquinas?

## 🔗 Más detalle

- [🐍 Medición de tiempo](../Python.md#medición-del-tiempo-y-el-tamaño)
- [🔥 Métricas y latencia](../PyTorch.md#métricas-parámetros-y-latencia)
- [📖 Recorrido de Python](Python.md)
- [📖 Conceptos de PyTorch](PyTorch.md)
- [📜 Código del ejercicio](report.py)
- [🏠 Exercise 03 en el índice](../README.md#exercise-03--metrics-and-size)

[⬆️ Volver arriba](#exercise-03--metrics-and-size) ·
[🏠 Volver a Ship it](../README.md#arriba)
