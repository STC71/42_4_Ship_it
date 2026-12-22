# 🔥 PyTorch · Distribuir los pesos con el paquete

[🏠 Exercise 04](README.md) ·
[🐍 Python](Python.md) ·
[📚 Índice de Ship it](../README.md#exercise-04--package-the-model)

## Arquitectura del paquete

`PredictorModel` implementa las mismas capas y nombres de parámetros que
`ShipClassifier`. Esa compatibilidad permite cargar su `state_dict` sin
transformaciones ni mapeos especiales.

`prepare_package.py` inicializa la semilla, genera datos toy y entrena el
modelo. A continuación guarda solo el `state_dict` como
`dl_predictor/model.pt`. El archivo de pesos se distribuye junto al código.

## Cargar un recurso instalado

La API `predict` convierte la muestra en tensor float, añade dimensión de
batch, reconstruye el modelo y carga los pesos desde los recursos del paquete.
`weights_only=True` carga tensores sin deserializar un objeto modelo arbitrario.

Después, `eval()` y `no_grad()` preparan una inferencia sin aprendizaje. La
función devuelve la clase como entero de Python, no como tensor de un elemento,
para mantener una interfaz simple para otros programas.

## Validar una instalación real

El runner construye un wheel, lo instala en un directorio aislado y llama a
`predict` desde ese destino. También consulta metadatos de la distribución y
comprueba que `torch` figure como dependencia. Esta prueba detecta si el
paquete olvidó incluir sus pesos o su módulo público.

---

[⬆️ Exercise 04](README.md) ·
[🐍 Guía de Python](Python.md) ·
[🏠 Ship it](../README.md#arriba)
