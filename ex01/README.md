# 🔍 Exercise 01 · Fine-tune

[🏠 Ship it](../README.md#exercise-01--fine-tune) ·
[🐍 Python](../Python.md#funciones-de-entrenamiento-y-métricas) ·
[🔥 PyTorch](../PyTorch.md#fine-tuning)

## 🎯 Objetivo

Continuar el entrenamiento de un modelo ya ajustado para una tarea distinta y
observar si mejora su rendimiento en esa nueva tarea.

## 🧩 El recorrido

[`finetune.py`](finetune.py) inicia un clasificador con tres logits y lo
preentrena en una tarea binaria. Después mide accuracy en tres nubes de clases,
aplica un learning rate menor y vuelve a medir.

Este ejemplo construye el modelo preentrenado en el mismo programa para que
sea reproducible y autocontenido. No representa un checkpoint externo; enseña
la mecánica de adaptación sin descargar datos ni pesos.

## ▶️ Ejecutar

```bash
python3 ex01/finetune.py
```

La accuracy después del fine-tuning debe ser claramente mayor que antes.

## ✅ Preguntas de defensa

1. ¿Qué parámetros conserva el modelo antes de empezar el ajuste?
2. ¿Por qué usamos una tasa de aprendizaje menor al adaptar?
3. ¿Qué mide la accuracy antes frente a la accuracy después?
4. ¿Qué limitación tiene usar datos toy en vez de un dataset real?

## 🔗 Más detalle

- [🐍 Funciones de entrenamiento](../Python.md#funciones-de-entrenamiento-y-métricas)
- [🔥 Fine-tuning](../PyTorch.md#fine-tuning)
- [📖 Recorrido de Python](Python.md)
- [📖 Conceptos de PyTorch](PyTorch.md)
- [📜 Código del ejercicio](finetune.py)
- [🏠 Exercise 01 en el índice](../README.md#exercise-01--fine-tune)

[⬆️ Volver arriba](#exercise-01--fine-tune) ·
[🏠 Volver a Ship it](../README.md#arriba)
