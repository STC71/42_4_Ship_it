<p align="center">
  <img src="../0_Tensors/imgs/banner_0.png" alt="Piscine Deep Learning — 4 · Ship it" width="100%">
</p>

> **Resumen:** guardamos y adaptamos modelos, servimos predicciones, medimos
> su rendimiento y creamos un paquete instalable.

**Versión:** 1.0  
**Estado:** 🧪 Beta Testing  
**Autor:** sternero · 42 Málaga

<a id="arriba"></a>

## 🧭 Índice

- [Auditoría del subject](#-subject-audit--auditoría-del-subject)
- [Prólogo](#-prólogo)
- [Reglas generales](#-reglas-generales)
- [Ejercicios](#-ejercicios)
  - [Exercise 00 — Save and load](#exercise-00--save-and-load)
  - [Exercise 01 — Fine-tune](#exercise-01--fine-tune)
  - [Exercise 02 — Inference CLI](#exercise-02--inference-cli)
  - [Exercise 03 — Metrics and size](#exercise-03--metrics-and-size)
  - [Exercise 04 — Package the model](#exercise-04--package-the-model)
- [Comprobación local](#-comprobación-local)

**Ruta:** [← Sequences](../3_Sequences/README.md) ·
[🏠 Índice de la piscine](../README.md) · **Fin de la ruta**

---

## 🔎 Subject audit / Auditoría del subject

| Página | Ejercicio | Hallazgo | Corrección propuesta | Confianza |
|---|---|---|---|---|
| — | — | No hemos encontrado erratas, incoherencias o errores confirmados en el subject revisado. | — | Alta |

⬆️ [Volver arriba](#arriba)

---

## 📖 Prólogo

Un modelo que solo existe en el proceso que lo entrenó todavía no está listo
para usarse. La última etapa es **entregarlo**: guardar parámetros que puedan
recargarse, adaptarlo a otra tarea, ofrecer una interfaz de predicción, medir
calidad, tamaño y latencia, y empaquetar los pesos junto al código.

Este módulo conecta esos pasos con un clasificador pequeño de tres clases
sobre datos sintéticos. Usar el mismo problema toy en los ejercicios permite
que el checkpoint, la CLI, el informe y el paquete se prueben juntos sin
descargar datasets ni depender de una GPU.

---

## 📋 Reglas generales

- **Python ≥ 3.10**.
- Se permite PyTorch (`torch`) en los ejercicios. Para empaquetar se usan
  herramientas estándar como `setuptools`, `pip` y `build`; se permite
  `torchvision` o `transformers` solo si se reutiliza un modelo anterior.
- No usamos NumPy ni scikit-learn. Los imports son explícitos; no usamos
  `from torch import *`.
- No se permiten variables globales. Las funciones y métodos tienen
  documentación y cada programa contiene un `main()`.
- Cada `main()` inicializa el generador con `torch.manual_seed(42)`.
- Los checkpoints contienen `state_dict` y metadatos, no objetos Python
  serializados completos. Las cargas usan `weights_only=True`.
- **By Odin, by Thor! Use your brain!!!**

---

## 🏋️ Ejercicios

### Exercise 00 — Save and load

| Campo | Valor |
|---|---|
| **Directorio** | `ex00/` |
| **Archivo a entregar** | `checkpoint.py` |
| **Autorizado** | `torch` |

Entrenamos el MLP toy, guardamos `state_dict` y la información mínima para
reconstruir su arquitectura. Después creamos una instancia nueva, cargamos los
pesos y verificamos que las clases predichas sean idénticas.

- [🔍 Guía paso a paso](ex00/README.md)
- [🐍 Guía de Python](Python.md#rutas-y-serialización)
- [🔥 Guía de PyTorch](PyTorch.md#state_dict-y-checkpoints)
- [📜 Código comentado](ex00/checkpoint.py)

---

### Exercise 01 — Fine-tune

| Campo | Valor |
|---|---|
| **Directorio** | `ex01/` |
| **Archivo a entregar** | `finetune.py` |
| **Autorizado** | `torch`, `torchvision`, `transformers` |

Preentrenamos el clasificador en una tarea binaria sintética, medimos cómo se
comporta en una nueva tarea de tres clases y lo adaptamos con una tasa de
aprendizaje menor. Se muestran accuracy antes y después.

- [🔍 Guía paso a paso](ex01/README.md)
- [🐍 Guía de Python](Python.md#funciones-de-entrenamiento-y-métricas)
- [🔥 Guía de PyTorch](PyTorch.md#fine-tuning)
- [📜 Código comentado](ex01/finetune.py)

---

### Exercise 02 — Inference CLI

| Campo | Valor |
|---|---|
| **Directorio** | `ex02/` |
| **Archivo a entregar** | `predict.py` |
| **Autorizado** | `torch` |

El CLI acepta la ruta a un archivo que contiene un tensor de dos características,
carga el checkpoint del ejercicio 00 una vez y muestra la clase y su
probabilidad. Un argumento incorrecto o archivo inexistente produce un
`AssertionError` legible y termina con código de error.

- [🔍 Guía paso a paso](ex02/README.md)
- [🐍 Guía de Python](Python.md#argumentos-de-terminal-y-errores)
- [🔥 Guía de PyTorch](PyTorch.md#inferencia-segura)
- [📜 Código comentado](ex02/predict.py)

---

### Exercise 03 — Metrics and size

| Campo | Valor |
|---|---|
| **Directorio** | `ex03/` |
| **Archivo a entregar** | `report.py` |
| **Autorizado** | `torch` |

Sobre un test sintético separado reportamos accuracy, número de parámetros,
tamaño del checkpoint en megabytes y latencia media por muestra. La medición
calienta el modelo y promedia muchas inferencias.

- [🔍 Guía paso a paso](ex03/README.md)
- [🐍 Guía de Python](Python.md#medición-del-tiempo-y-el-tamaño)
- [🔥 Guía de PyTorch](PyTorch.md#métricas-parámetros-y-latencia)
- [📜 Código comentado](ex03/report.py)

---

### Exercise 04 — Package the model

| Campo | Valor |
|---|---|
| **Directorio** | `ex04/` |
| **Archivos a entregar** | `*.py`, `*.toml`, `README.md`, `LICENSE` |
| **Autorizado** | herramientas de empaquetado |

Construimos `dl_predictor` con `pyproject.toml`, licencia MIT, código,
metadatos y pesos del modelo. Su función pública `predict(sample)` acepta una
muestra de dos características y devuelve la clase como entero.

- [🔍 Guía paso a paso](ex04/README.md)
- [🐍 Guía de Python](Python.md#paquetes-y-recursos)
- [🔥 Guía de PyTorch](PyTorch.md#distribución-de-pesos)
- [📦 Proyecto instalable](ex04/)

---

## 🧪 Comprobación local

Desde `4_Ship_it/`, ejecutamos:

```bash
./run_test.sh
```

La suite verifica sintaxis y estilo, crea el checkpoint, compara predicciones,
prueba el CLI tanto en éxito como en errores, comprueba fine-tuning y métricas,
genera los pesos del paquete, construye un wheel e instala el wheel en una
carpeta temporal para probar `predict`.

Los artefactos de ejecución del checkpoint y la distribución (`artifacts/`,
`dist/`, `build/`) no se guardan dentro del paquete fuente. Para ejecutar un
ejercicio manualmente:

```bash
python3 ex00/checkpoint.py
python3 ex01/finetune.py
python3 ex02/predict.py path/to/sample.pt
python3 ex03/report.py
python3 ex04/prepare_package.py
```

La construcción de la distribución se realiza desde `ex04/`:

```bash
python3 -m pip install build
python3 -m build
```

---

⬆️ [Volver arriba](#arriba) ·
[← Sequences](../3_Sequences/README.md) ·
[🏠 Índice](../README.md) · **Fin de la ruta**

<div align="center">

Piscine Pedago Deep Learning — Versión Beta — sternero — 42 Málaga

</div>
