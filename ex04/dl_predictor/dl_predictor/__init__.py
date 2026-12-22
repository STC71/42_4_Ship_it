"""Interfaz pública del paquete dl_predictor."""

import importlib.resources

import torch

from dl_predictor.model import PredictorModel


def predict(sample: "torch.Tensor | list[float]") -> int:
    """Devuelve la clase predicha para una muestra de dos características."""
    inputs = torch.as_tensor(sample, dtype=torch.float32)
    assert inputs.shape == (2,)

    weights_path = importlib.resources.files("dl_predictor").joinpath(
        "model.pt"
    )
    with weights_path.open("rb") as weights_file:
        state_dict = torch.load(
            weights_file, map_location="cpu", weights_only=True
        )
    model = PredictorModel()
    model.load_state_dict(state_dict)
    model.eval()
    with torch.no_grad():
        prediction = model(inputs.unsqueeze(0)).argmax(dim=1)
    return int(prediction[0].item())
