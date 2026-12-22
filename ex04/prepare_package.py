#!/usr/bin/env python3
"""Genera los pesos reproducibles que distribuye dl_predictor."""

import pathlib
import sys

import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ship_model import ShipClassifier, make_dataset, train_model  # noqa: E402


def main() -> None:
    """Entrena el clasificador toy y guarda su state_dict en el paquete."""
    torch.manual_seed(42)
    inputs, labels = make_dataset(200)
    model = ShipClassifier()
    train_model(model, inputs, labels, epochs=160, learning_rate=0.02)
    model.eval()
    package_directory = pathlib.Path(__file__).parent / "dl_predictor"
    weights_path = package_directory / "dl_predictor" / "model.pt"
    weights_path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), weights_path)
    print(f"Packaged model weights: {weights_path}")


if __name__ == "__main__":
    main()
