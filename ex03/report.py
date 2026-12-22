#!/usr/bin/env python3
"""Reporta calidad, tamaño y latencia de inferencia del checkpoint."""

import pathlib
import sys
import time

import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ex00.checkpoint import checkpoint_path, load_checkpoint  # noqa: E402
from ship_model import accuracy, make_dataset  # noqa: E402


def file_size_megabytes(path: pathlib.Path) -> float:
    """Devuelve el tamaño del archivo en megabytes decimales."""
    return path.stat().st_size / 1_000_000


def average_latency_ms(
    model: "torch.nn.Module",
    inputs: "torch.Tensor",
    repetitions: int = 100,
) -> float:
    """Promedia el tiempo de inferencia por muestra tras un calentamiento."""
    assert inputs.shape[0] > 0 and repetitions > 0
    model.eval()
    sample = inputs[:1]
    with torch.no_grad():
        for _ in range(10):
            model(sample)
        start = time.perf_counter()
        for _ in range(repetitions):
            model(sample)
        elapsed = time.perf_counter() - start
    return elapsed * 1000 / repetitions


def main() -> None:
    """Carga el checkpoint y calcula las métricas solicitadas."""
    torch.manual_seed(42)
    path = checkpoint_path()
    assert path.is_file(), "run ex00/checkpoint.py to create the checkpoint"
    model = load_checkpoint(path)
    torch.manual_seed(43)
    inputs, labels = make_dataset(100)
    parameter_count = sum(
        parameter.numel() for parameter in model.parameters()
    )

    print(f"Accuracy: {accuracy(model, inputs, labels):.2f}")
    print(f"Parameters: {parameter_count}")
    print(f"Checkpoint size: {file_size_megabytes(path):.2f} MB")
    print(
        "Average latency: "
        f"{average_latency_ms(model, inputs):.2f} ms/sample"
    )


if __name__ == "__main__":
    main()
