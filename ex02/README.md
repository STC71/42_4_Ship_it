# 🔍 Exercise 02 · Inference CLI

[🏠 Ship it](../README.md#exercise-02--inference-cli) ·
[🐍 Python](../Python.md#argumentos-de-terminal-y-errores) ·
[🔥 PyTorch](../PyTorch.md#inferencia-segura)

## 🎯 Objetivo

Exponer una predicción desde la terminal, cargando un input y un checkpoint
guardado sin reentrenar.

## 🧩 El recorrido

[`predict.py`](predict.py) acepta una ruta de muestra: un tensor float con
forma `[2]` guardado con `torch.save`. El checkpoint del modelo se busca en
`artifacts/model.pt`; lo crea Exercise 00.

La CLI valida los argumentos y las rutas, carga los pesos, calcula softmax y
devuelve clase y probabilidad. Los errores de uso y archivo ausente se
presentan con `AssertionError` y estado de salida no exitoso.

## ▶️ Ejecutar

Primero creamos el checkpoint y una muestra:

```bash
python3 ex00/checkpoint.py
python3 -c 'import torch; torch.save(torch.tensor([0.2, 1.4]), "sample.pt")'
python3 ex02/predict.py sample.pt
```

Una invocación sin argumentos muestra el uso esperado:

```bash
python3 ex02/predict.py
```

## ✅ Preguntas de defensa

1. ¿Por qué no se entrena el modelo dentro del CLI?
2. ¿Qué shape y dtype espera el archivo de entrada?
3. ¿Qué diferencia hay entre logits y probabilidades?
4. ¿Por qué se valida el checkpoint antes de inferir?

## 🔗 Más detalle

- [🐍 Argumentos de terminal](../Python.md#argumentos-de-terminal-y-errores)
- [🔥 Inferencia](../PyTorch.md#inferencia-segura)
- [📖 Recorrido de Python](Python.md)
- [📖 Conceptos de PyTorch](PyTorch.md)
- [📜 Código del ejercicio](predict.py)
- [🏠 Exercise 02 en el índice](../README.md#exercise-02--inference-cli)

[⬆️ Volver arriba](#exercise-02--inference-cli) ·
[🏠 Volver a Ship it](../README.md#arriba)
