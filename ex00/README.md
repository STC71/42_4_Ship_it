# 🔍 Exercise 00 · Save and load

[🏠 Ship it](../README.md#exercise-00--save-and-load) ·
[🐍 Python](../Python.md#rutas-y-serialización) ·
[🔥 PyTorch](../PyTorch.md#state_dict-y-checkpoints)

## 🎯 Objetivo

Guardar los parámetros del modelo, reconstruir una instancia nueva y verificar
que la salida de inferencia no cambia.

## 🧩 El recorrido

[`checkpoint.py`](checkpoint.py) entrena el MLP compartido en tres nubes
gaussianas y llama a `save_checkpoint`. El archivo contiene `state_dict` y
metadatos de forma. `load_checkpoint` crea una nueva instancia de la misma
arquitectura y restaura sus parámetros.

El programa compara las clases predichas para las mismas cinco muestras. No
guarda el objeto `nn.Module` completo, que dependería de rutas de importación
y detalles de implementación.

## ▶️ Ejecutar

Desde `4_Ship_it/`:

```bash
python3 ex00/checkpoint.py
```

El checkpoint se guarda en `artifacts/model.pt`, compartido por la CLI y el
informe.

## ✅ Preguntas de defensa

1. ¿Qué contiene `state_dict`?
2. ¿Por qué se crea un modelo nuevo antes de cargar los pesos?
3. ¿Qué compara `torch.equal` en la prueba?
4. ¿Por qué es más portable guardar pesos que serializar el objeto modelo?

## 🔗 Más detalle

- [🐍 Rutas y serialización](../Python.md#rutas-y-serialización)
- [🔥 Checkpoints](../PyTorch.md#state_dict-y-checkpoints)
- [📖 Recorrido de Python](Python.md)
- [📖 Conceptos de PyTorch](PyTorch.md)
- [📜 Código del ejercicio](checkpoint.py)
- [🏠 Exercise 00 en el índice](../README.md#exercise-00--save-and-load)

[⬆️ Volver arriba](#exercise-00--save-and-load) ·
[🏠 Volver a Ship it](../README.md#arriba)
