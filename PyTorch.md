# 🔥 PyTorch · De entrenar a distribuir

[🏠 4_Ship_it](README.md) · [🐍 Python](Python.md)

## `state_dict` y checkpoints

[`checkpoint.py`](ex00/checkpoint.py) serializa el `state_dict`, un
diccionario de tensores con los parámetros del modelo, junto a metadatos
simples de la arquitectura. Para cargarlo construye primero un modelo nuevo y
llama a `load_state_dict`.

Esta separación evita acoplar el archivo a la ruta Python donde se definió el
objeto. La carga limita la deserialización a pesos con `weights_only=True`.
Después de recargar, comparamos las clases predichas con `torch.equal`.

## Fine-tuning

[`finetune.py`](ex01/finetune.py) primero entrena el clasificador en una tarea
binaria, luego mide su accuracy en datos de tres clases y adapta los
parámetros con una tasa de aprendizaje menor. En aprendizaje profundo,
fine-tuning es continuar el entrenamiento de parámetros ya aprendidos para
una tarea nueva.

El ejemplo sintético mantiene la demostración autocontenida y repetible. La
accuracy anterior mide transferencia a una tarea distinta; la posterior mide
si la adaptación aprendió las nuevas clases.

## Inferencia segura

[`predict.py`](ex02/predict.py) carga un tensor serializado por el usuario y
los pesos de confianza guardados por Exercise 00. `torch.softmax` convierte
los logits en probabilidades; `argmax` selecciona la clase más probable.
`torch.no_grad()` evita construir un grafo de entrenamiento durante la
inferencia.

El formato de entrada es un tensor float con forma `[2]`. El modelo se carga
una vez por invocación del CLI y no se entrena dentro de la herramienta.

## Métricas, parámetros y latencia

[`report.py`](ex03/report.py) cuenta parámetros con `numel()` sobre los
parámetros del modelo. Accuracy se calcula sobre datos generados con otra
semilla, para que sean independientes de los usados al crear el checkpoint.

La latencia media se mide sobre muchas ejecuciones de una muestra, tras diez
pasadas de calentamiento. El valor depende de CPU, GPU y carga del sistema; el
método de medida importa más que el número impreso.

## Distribución de pesos

El subpaquete [`dl_predictor`](ex04/dl_predictor/dl_predictor/) incluye la
misma arquitectura y un `state_dict` empaquetado como recurso. `predict`
instancia el modelo, carga sus pesos, calcula logits y devuelve la clase.

El wheel y el archivo fuente deben incluir `model.pt`; sin él, el paquete no
puede realizar una predicción. La prueba de instalación temporal verifica que
el recurso funciona después de construir e instalar la distribución.

---

[⬆️ PyTorch explicado](README.md#arriba) ·
[🔍 Ejercicios](README.md#-ejercicios) ·
[🐍 Guía de Python](Python.md)
