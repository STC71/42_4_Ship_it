#!/usr/bin/env python3
"""Arquitectura y datos sintéticos compartidos por los ejercicios."""

import torch


class ShipClassifier(torch.nn.Module):
    """MLP pequeño que clasifica puntos en dos dimensiones."""

    def __init__(self, num_classes: int = 3) -> None:
        """Crea una capa oculta y una salida para cada clase."""
        super().__init__()
        self.network = torch.nn.Sequential(
            torch.nn.Linear(2, 200),
            torch.nn.ReLU(),
            torch.nn.Linear(200, num_classes),
        )

    def forward(self, inputs: "torch.Tensor") -> "torch.Tensor":
        """Devuelve logits para un batch de puntos."""
        return self.network(inputs)


def make_dataset(
    samples_per_class: int,
    num_classes: int = 3,
) -> "tuple[torch.Tensor, torch.Tensor]":
    """Genera nubes gaussianas separables para clasificación."""
    assert samples_per_class > 0
    assert num_classes == 3
    centers = torch.tensor([[-2.0, -1.5], [2.0, -1.5], [0.0, 2.0]])
    inputs = torch.cat(
        [
            torch.randn(samples_per_class, 2) + centers[class_index]
            for class_index in range(num_classes)
        ]
    )
    labels = torch.cat(
        [
            torch.full((samples_per_class,), class_index, dtype=torch.long)
            for class_index in range(num_classes)
        ]
    )
    return inputs, labels


def train_model(
    model: "torch.nn.Module",
    inputs: "torch.Tensor",
    labels: "torch.Tensor",
    epochs: int,
    learning_rate: float,
) -> None:
    """Entrena el modelo sobre un tensor pequeño de forma full-batch."""
    loss_fn = torch.nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    for _ in range(epochs):
        model.train()
        optimizer.zero_grad()
        loss = loss_fn(model(inputs), labels)
        loss.backward()
        optimizer.step()


def accuracy(
    model: "torch.nn.Module",
    inputs: "torch.Tensor",
    labels: "torch.Tensor",
) -> float:
    """Devuelve la proporción de etiquetas predichas correctamente."""
    model.eval()
    with torch.no_grad():
        predictions = model(inputs).argmax(dim=1)
        return (predictions == labels).float().mean().item()
