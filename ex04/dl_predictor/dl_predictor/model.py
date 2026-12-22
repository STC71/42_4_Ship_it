"""Arquitectura incluida en el paquete dl_predictor."""

import torch


class PredictorModel(torch.nn.Module):
    """MLP compacto para clasificación de puntos bidimensionales."""

    def __init__(self) -> None:
        """Construye las capas usadas para generar los pesos del paquete."""
        super().__init__()
        self.network = torch.nn.Sequential(
            torch.nn.Linear(2, 200),
            torch.nn.ReLU(),
            torch.nn.Linear(200, 3),
        )

    def forward(self, sample: "torch.Tensor") -> "torch.Tensor":
        """Devuelve logits para una muestra o un batch."""
        return self.network(sample)
