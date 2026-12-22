#!/usr/bin/env python3
"""Guarda y recarga los pesos de un modelo pequeño."""

import pathlib
import sys

import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ship_model import ShipClassifier, make_dataset, train_model  # noqa: E402


def checkpoint_path() -> pathlib.Path:
    """Devuelve la ruta persistente del checkpoint compartido."""
    module_root = pathlib.Path(__file__).resolve().parents[1]
    return module_root / "artifacts" / "model.pt"


def save_checkpoint(
    model: "torch.nn.Module",
    path: pathlib.Path,
) -> None:
    """Guarda únicamente los pesos y metadatos necesarios para reconstruir."""
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "state_dict": model.state_dict(),
            "num_classes": 3,
            "input_features": 2,
        },
        path,
    )


def load_checkpoint(path: pathlib.Path) -> "ShipClassifier":
    """Construye el modelo y carga sus pesos desde un checkpoint validado."""
    checkpoint = torch.load(path, map_location="cpu", weights_only=True)
    assert checkpoint["num_classes"] == 3
    assert checkpoint["input_features"] == 2
    model = ShipClassifier(num_classes=checkpoint["num_classes"])
    model.load_state_dict(checkpoint["state_dict"])
    return model


def main() -> None:
    """Entrena un ejemplo, guarda pesos y demuestra una recarga exacta."""
    torch.manual_seed(42)
    inputs, labels = make_dataset(100)
    model = ShipClassifier()
    train_model(model, inputs, labels, epochs=120, learning_rate=0.02)
    model.eval()
    with torch.no_grad():
        predictions_before = model(inputs[:5]).argmax(dim=1)

    path = checkpoint_path()
    save_checkpoint(model, path)
    reloaded_model = load_checkpoint(path)
    with torch.no_grad():
        predictions_after = reloaded_model(inputs[:5]).argmax(dim=1)

    print(f"Predictions before saving : {predictions_before}")
    print(f"Predictions after reload  : {predictions_after}")
    print(f"Match: {torch.equal(predictions_before, predictions_after)}")


if __name__ == "__main__":
    main()
