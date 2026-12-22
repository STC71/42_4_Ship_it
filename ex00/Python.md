# 🐍 Python · Leer `checkpoint.py`

[🏠 Exercise 00](README.md) ·
[🔥 PyTorch](PyTorch.md) ·
[📚 Índice de Ship it](../README.md#exercise-00--save-and-load)

## 🧭 Qué aprenderás

Esta guía sigue la ejecución de [`checkpoint.py`](checkpoint.py): imports,
rutas con `pathlib`, funciones con argumentos explícitos, serialización y el
punto de entrada `main`.

## 1. Imports

```python
import pathlib
import sys
import torch
```

`pathlib` representa rutas como objetos; `sys` permite preparar el path de
imports al ejecutar el script desde otra carpeta. `torch` es la dependencia
del modelo. Se importan módulos explícitamente para que el lector sepa de
dónde procede cada nombre.

## 2. Importar código compartido

```python
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ship_model import ShipClassifier, make_dataset, train_model
```

`__file__` identifica el archivo actual. `resolve()` lo convierte en una ruta
absoluta y `parents[1]` apunta a la raíz de `4_Ship_it`. Al añadir esa ruta al
principio de `sys.path`, el script puede encontrar `ship_model.py` aunque se
ejecute desde `ex00/`.

La línea `noqa` que aparece en el código informa a flake8 de que el import
local está deliberadamente después de la preparación de ruta. No desactiva el
resto de comprobaciones del archivo.

## 3. Construir una ruta del proyecto

```python
def checkpoint_path() -> pathlib.Path:
    module_root = pathlib.Path(__file__).resolve().parents[1]
    return module_root / "artifacts" / "model.pt"
```

`/` entre objetos `Path` une partes de una ruta. De esta forma no se
construyen rutas con concatenación de texto ni se depende de la carpeta de
trabajo actual.

## 4. Guardar y cargar

`save_checkpoint(model, path)` crea la carpeta padre si no existe y serializa
un diccionario con tensores y enteros. `load_checkpoint(path)` recibe la ruta,
crea un modelo nuevo y restaura su estado.

El objeto `model` no es una variable global. Cada función declara en sus
parámetros qué necesita y cada valor local existe solo durante su llamada.

## 5. Punto de entrada

`main()` coordina el ejemplo. La condición final
`if __name__ == "__main__":` permite ejecutar la demostración directamente
sin ejecutarla al importar funciones desde otro archivo.

---

[⬆️ Exercise 00](README.md) ·
[🔥 Guía de PyTorch](PyTorch.md) ·
[🏠 Ship it](../README.md#arriba)
