# 🔥 PyTorch · Checkpoints y `state_dict`

[🏠 Exercise 00](README.md) ·
[🐍 Python](Python.md) ·
[📚 Índice de Ship it](../README.md#exercise-00--save-and-load)

## El estado de un módulo

`ShipClassifier` contiene capas lineales y una activación. PyTorch registra los
pesos y biases como parámetros. `model.state_dict()` devuelve un diccionario
de los tensores con nombre que describen ese estado.

No guardamos `torch.save(model)`: guardar la instancia completa ata el archivo
a la ruta e identidad de la clase Python. Si movemos o renombramos el módulo,
el objeto podría no poder reconstruirse.

## Guardar datos explícitos

El checkpoint guarda:

```python
{
    "state_dict": model.state_dict(),
    "num_classes": 3,
    "input_features": 2,
}
```

Los enteros son metadatos simples que describen la arquitectura. Los pesos
son tensores. El formato deja claro qué debe recrearse para leer esos pesos.

## Reconstruir antes de cargar

`load_checkpoint` crea un `ShipClassifier` nuevo y llama a
`load_state_dict(checkpoint["state_dict"])`. PyTorch comprueba que los nombres
y las formas de los parámetros sean compatibles. Si no lo son, lanza un error
en lugar de ajustar silenciosamente una arquitectura distinta.

`weights_only=True` restringe la carga a datos apropiados para pesos y
metadatos sencillos; `map_location="cpu"` permite cargar el checkpoint en CPU
aunque se hubiese creado en otro dispositivo.

## Demostrar equivalencia

El programa calcula los logits antes y después de la serialización y compara
las clases resultantes con `torch.equal`. La prueba garantiza que las
predicciones discretas coinciden para ese batch. Si se quisiera comparar cada
logit con una tolerancia numérica se podría usar `torch.allclose`.

---

[⬆️ Exercise 00](README.md) ·
[🐍 Guía de Python](Python.md) ·
[🏠 Ship it](../README.md#arriba)
