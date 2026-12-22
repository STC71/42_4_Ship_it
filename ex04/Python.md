# 🐍 Python · Paquetes y recursos

[🏠 Exercise 04](README.md) ·
[🔥 PyTorch](PyTorch.md) ·
[📚 Índice de Ship it](../README.md#exercise-04--package-the-model)

## Estructura del paquete

`pyproject.toml` describe cómo construir el proyecto. El código importable
vive en `dl_predictor/dl_predictor/`; el directorio exterior `ex04/` contiene
metadatos, README y licencia.

El valor `package-dir` le dice a setuptools que el directorio exterior
`dl_predictor/` contiene el paquete importable. El paquete resultante se llama
`dl_predictor`, con el módulo `__init__.py` como interfaz pública.

## Metadatos y dependencias

La sección `[project]` define nombre, versión, descripción, licencia,
requisito de Python y dependencia runtime `torch`. Así pip puede instalar y
mostrar metadatos sin leer el código fuente.

`[tool.setuptools.package-data]` incluye `model.pt` dentro del paquete. Un
archivo que existe en la carpeta de desarrollo pero no está en la
distribución no llegará a los usuarios.

## Recursos independientes de la ruta

`importlib.resources.files("dl_predictor")` busca recursos asociados al
paquete instalado. `joinpath("model.pt")` localiza los pesos y `open("rb")`
los abre en modo binario. No se construye una ruta dependiente del directorio
actual.

## Wheel y prueba aislada

`pip wheel` construye un wheel, un archivo de distribución instalable. El
runner instala ese wheel en un directorio temporal con `--target`, lo añade a
`PYTHONPATH` y comprueba la importación pública. Así se prueba lo que recibiría
un usuario sin modificar el entorno global.

---

[⬆️ Exercise 04](README.md) ·
[🔥 Guía de PyTorch](PyTorch.md) ·
[🏠 Ship it](../README.md#arriba)
