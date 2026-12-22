# 🐍 Python · Argumentos de terminal y errores

[🏠 Exercise 02](README.md) ·
[🔥 PyTorch](PyTorch.md) ·
[📚 Índice de Ship it](../README.md#exercise-02--inference-cli)

## `sys.argv`

Al lanzar `python predict.py sample.pt`, Python construye una lista de
argumentos. `sys.argv[0]` identifica el programa; `sys.argv[1]` contiene la
ruta de entrada. Por tanto, `len(sys.argv)` debe ser exactamente 2.

El CLI comprueba primero el número de argumentos y luego pasa la ruta a
`predict_file`. Esto separa la interfaz de terminal de la lógica que puede
probarse llamando a una función.

## Rutas y validación

`pathlib.Path(sys.argv[1])` convierte el texto recibido en un objeto de ruta.
`is_file()` comprueba que exista un archivo normal antes de intentar abrirlo.
El checkpoint se valida de forma independiente.

Después se comprueba el tipo y la forma del tensor. Una forma incorrecta no
debe reinterpretarse como una entrada válida.

## Errores explícitos y códigos de salida

El contrato del ejercicio pide mostrar `AssertionError` cuando faltan
argumentos o archivos. `main` imprime el error y sale con código 1; la falta
de argumentos usa código 2. Las excepciones diferentes —por ejemplo, un
checkpoint corrupto— no se capturan como si fueran un error normal de uso.

---

[⬆️ Exercise 02](README.md) ·
[🔥 Guía de PyTorch](PyTorch.md) ·
[🏠 Ship it](../README.md#arriba)
