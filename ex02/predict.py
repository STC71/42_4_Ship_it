#!/usr/bin/env python3
"""CLI para predecir una muestra usando un checkpoint guardado."""

import pathlib
import sys

import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ex00.checkpoint import checkpoint_path, load_checkpoint  # noqa: E402


def predict_file(input_path: pathlib.Path) -> tuple[int, float]:
    """Carga un tensor de muestra y devuelve clase y probabilidad."""
    assert input_path.is_file(), f"input file not found: {input_path}"
    model_path = checkpoint_path()
    assert model_path.is_file(), f"model checkpoint not found: {model_path}"
    sample = torch.load(input_path, map_location="cpu", weights_only=True)
    assert isinstance(sample, torch.Tensor) and sample.shape == (2,)
    model = load_checkpoint(model_path)
    model.eval()
    with torch.no_grad():
        probabilities = torch.softmax(model(sample.unsqueeze(0)), dim=1)[0]
        predicted_class = int(probabilities.argmax().item())
        confidence = float(probabilities[predicted_class].item())
    return predicted_class, confidence


def main() -> None:
    """Valida argumentos y muestra la predicción de una muestra serializada."""
    torch.manual_seed(42)
    if len(sys.argv) != 2:
        print("AssertionError: usage: python predict.py <input_file>")
        raise SystemExit(2)
    try:
        predicted_class, probability = predict_file(pathlib.Path(sys.argv[1]))
    except AssertionError as error:
        print(f"AssertionError: {error}")
        raise SystemExit(1) from error
    print(
        f"Predicted class: {predicted_class} "
        f"(probability {probability:.2f})"
    )


if __name__ == "__main__":
    main()
