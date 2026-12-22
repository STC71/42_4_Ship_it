# 🔥 PyTorch · Qué significa fine-tuning

[🏠 Exercise 01](README.md) ·
[🐍 Python](Python.md) ·
[📚 Índice de Ship it](../README.md#exercise-01--fine-tune)

## De una tarea previa a una tarea nueva

El ejercicio entrena primero `ShipClassifier` en una regla binaria: el signo
de la primera coordenada determina la etiqueta. Después se mide sobre tres
nubes gaussianas de clases y se continúa actualizando los mismos parámetros
para aprender esa clasificación.

No se crea un segundo modelo entre ambas tareas. Esa continuidad de
parámetros es lo que permite hablar de adaptación o fine-tuning.

## Learning rate más bajo

La primera llamada a `train_model` usa una tasa de aprendizaje de `0.02`; la
adaptación utiliza `0.005`. Un paso más pequeño reduce el tamaño de cada
actualización mientras reutilizamos lo aprendido.

La tasa baja no garantiza por sí sola una mejora: también importan la tarea,
los datos, las etiquetas y el número de pasos. Por eso el programa mide y
compara la accuracy en un conjunto test que queda apartado de las
actualizaciones.

## Qué no demuestra el toy

El origen y destino son datos sintéticos y comparten dos características.
Esto enseña el flujo de entrenamiento continuo, pero no demuestra
transferencia semántica entre datasets reales. En un proyecto real se
documentan el origen de los pesos, la preparación de datos y las métricas de
validación.

---

[⬆️ Exercise 01](README.md) ·
[🐍 Guía de Python](Python.md) ·
[🏠 Ship it](../README.md#arriba)
