# 🐍 Python · Herramientas que usamos en Ship it

[🏠 4_Ship_it](README.md) · [🔥 PyTorch](PyTorch.md)

## Rutas y serialización

En [`checkpoint.py`](ex00/checkpoint.py), `pathlib.Path` representa una ruta
como objeto. `Path(__file__).resolve()` localiza el archivo de código sin
depender de la carpeta desde la que ejecutamos el programa; `parents[1]`
sube desde `ex00/` hasta la raíz del módulo.

Un directorio se crea con `mkdir(parents=True, exist_ok=True)`. Así el
checkpoint se puede guardar aunque la carpeta aún no exista.

## Funciones de entrenamiento y métricas

[`ship_model.py`](ship_model.py) separa arquitectura, datos y operaciones
reutilizables. `train_model` recibe el modelo y sus datos explícitamente.
`accuracy` recibe el mismo modelo y etiquetas, y devuelve un número de Python.
Los ejercicios importan esas funciones y deciden cuándo entrenar o medir.

Los imports del módulo compartido usan la ruta del archivo para encontrar la
raíz del proyecto. No dependen de una variable global con el directorio actual.

## Argumentos de terminal y errores

[`predict.py`](ex02/predict.py) lee `sys.argv`: el elemento cero es el nombre
del programa y el siguiente, la ruta de muestra. Se comprueba que haya
exactamente un argumento adicional y que tanto la muestra como el checkpoint
existan antes de cargarlos.

`AssertionError` describe las condiciones explícitas que exige el ejercicio.
El `try/except` del punto de entrada presenta el mensaje esperado al usuario y
termina con un código distinto de cero; no convierte otros errores de
serialización o formato en éxitos falsos.

## Medición del tiempo y el tamaño

En [`report.py`](ex03/report.py), `time.perf_counter()` mide intervalos cortos
con un reloj monotónico. Primero se calienta el modelo; después se cronometra
un conjunto de pasadas y se divide el tiempo total por el número de muestras.

`Path.stat().st_size` proporciona el tamaño en bytes. Dividir por un millón
produce megabytes decimales, que es lo que imprime el informe.

## Paquetes y recursos

[`pyproject.toml`](ex04/pyproject.toml) declara metadatos, dependencias y los
archivos que forman parte de la distribución. `model.pt` es un recurso
incluido dentro del paquete, no una ruta absoluta de la máquina de desarrollo.

`importlib.resources.files(...)` permite localizar ese recurso tanto en el
árbol fuente como en una instalación. La función `predict` constituye la API
pública que consume otro programa.

---

[⬆️ Python explicado](README.md#arriba) ·
[🔍 Ejercicios](README.md#-ejercicios) ·
[🔥 Guía de PyTorch](PyTorch.md)
