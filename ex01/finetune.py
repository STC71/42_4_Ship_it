#!/usr/bin/env python3
"""Adapta un clasificador previamente entrenado a tres clases."""

import pathlib
import sys

import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ship_model import (  # noqa: E402
    ShipClassifier,
    accuracy,
    make_dataset,
    train_model,
)


def make_source_task() -> "tuple[torch.Tensor, torch.Tensor]":
    """Genera una tarea binaria previa para inicializar el modelo."""
    inputs = torch.randn(600, 2)
    labels = (inputs[:, 0] > 0).long()
    return inputs, labels


def main() -> None:
    """Compara accuracy antes y después de adaptar la cabeza del modelo."""
    torch.manual_seed(42)
    source_inputs, source_labels = make_source_task()
    model = ShipClassifier()
    train_model(
        model,
        source_inputs,
        source_labels,
        epochs=80,
        learning_rate=0.02,
    )

    target_inputs, target_labels = make_dataset(200)
    permutation = torch.randperm(target_inputs.shape[0])
    target_inputs = target_inputs[permutation]
    target_labels = target_labels[permutation]
    train_inputs, test_inputs = target_inputs[:480], target_inputs[480:]
    train_labels, test_labels = target_labels[:480], target_labels[480:]
    before = accuracy(model, test_inputs, test_labels)
    print(f"Accuracy before fine-tuning: {before:.2f}")
    print("Fine-tuning...")
    train_model(
        model,
        train_inputs,
        train_labels,
        epochs=100,
        learning_rate=0.005,
    )
    after = accuracy(model, test_inputs, test_labels)
    print(f"Accuracy after fine-tuning : {after:.2f}")


if __name__ == "__main__":
    main()
