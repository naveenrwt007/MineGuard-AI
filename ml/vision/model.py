from pathlib import Path

import torch
import torch.nn as nn
from torchvision import models


def load_crack_model(project_root, device=None):

    project_root = Path(project_root)

    if device is None:
        device = torch.device(
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

    model_path = (
        project_root
        / "ml"
        / "models"
        / "crack_detector_resnet18_v2.pth"
    )

    if not model_path.exists():
        raise FileNotFoundError(
            f"Crack model not found: {model_path}"
        )

    model = models.resnet18(weights=None)

    model.fc = nn.Linear(
        model.fc.in_features,
        2
    )

    state_dict = torch.load(
        model_path,
        map_location=device
    )

    model.load_state_dict(state_dict)

    model = model.to(device)
    model.eval()

    return model, device