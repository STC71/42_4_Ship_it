# 🔍 Exercise 04 · Package the model

[🏠 Ship it](../README.md#exercise-04--package-the-model) ·
[🐍 Python](../Python.md#paquetes-y-recursos) ·
[🔥 PyTorch](../PyTorch.md#distribución-de-pesos)

## 🎯 Objetivo

Distribuir código, metadatos y pesos entrenados en una distribución Python
instalable con `pip`.

## 🧩 El recorrido

El proyecto [`dl_predictor`](dl_predictor/) declara sus metadatos y
dependencia en [`pyproject.toml`](pyproject.toml). La clase de la red y la
función pública `predict` están dentro del paquete instalable. El archivo
`dl_predictor/model.pt` contiene los pesos y se incluye como package data.

[`prepare_package.py`](prepare_package.py) entrena el modelo toy con una
semilla fija y genera ese checkpoint. En `predict`, el recurso se busca con
`importlib.resources`, por lo que la predicción no depende de la carpeta desde
la que se invoque el paquete.

## ▶️ Construir e instalar

Desde `4_Ship_it/`:

```bash
python3 ex04/prepare_package.py
python3 -m pip wheel --no-deps --no-build-isolation \
    --wheel-dir ex04/dist ./ex04
python3 -m pip install ex04/dist/dl_predictor-0.0.1-py3-none-any.whl
python3 -m pip show -v dl_predictor
```

Después de instalar:

```python
from dl_predictor import predict

print(predict([0.2, -0.4]))
```

La API devuelve un entero que identifica la clase predicha. El wheel contiene
los pesos: no los busca fuera del paquete ni los vuelve a entrenar.

## ✅ Preguntas de defensa

1. ¿Qué metadatos declara `pyproject.toml`?
2. ¿Por qué `model.pt` debe declararse como package data?
3. ¿Cómo encuentra el paquete los pesos después de instalarse?
4. ¿Qué diferencia hay entre construir un wheel e instalarlo?

## 🔗 Más detalle

- [🐍 Paquetes y recursos](../Python.md#paquetes-y-recursos)
- [🔥 Distribuir pesos](../PyTorch.md#distribución-de-pesos)
- [📖 Recorrido de Python](Python.md)
- [📖 Conceptos de PyTorch](PyTorch.md)
- [📦 Proyecto dl_predictor](dl_predictor/)
- [🏠 Exercise 04 en el índice](../README.md#exercise-04--package-the-model)

[⬆️ Volver arriba](#exercise-04--package-the-model) ·
[🏠 Volver a Ship it](../README.md#arriba)
