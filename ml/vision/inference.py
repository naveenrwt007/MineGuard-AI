from pathlib import Path

import torch
import torch.nn.functional as F
from PIL import Image
from torchvision import transforms


vision_transform = transforms.Compose([
    transforms.Resize((224, 224)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def predict_crack(
    image_path,
    model,
    device
):

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    image = Image.open(
        image_path
    ).convert("RGB")

    tensor = vision_transform(
        image
    ).unsqueeze(0)

    tensor = tensor.to(device)

    model.eval()

    with torch.no_grad():

        output = model(tensor)

        probabilities = F.softmax(
            output,
            dim=1
        )[0]

    no_crack_probability = float(
        probabilities[0].item()
    )

    crack_probability = float(
        probabilities[1].item()
    )

    predicted_class = (
        "crack"
        if crack_probability >= 0.5
        else "no_crack"
    )

    return {
        "predicted_class":
            predicted_class,

        "crack_probability":
            crack_probability,

        "no_crack_probability":
            no_crack_probability
    }


def extract_visual_features(
    image_path,
    model,
    device
):

    result = predict_crack(
        image_path,
        model,
        device
    )

    return {
        "crack_score":
            result["crack_probability"],

        # Not implemented yet
        "surface_change_score":
            None,

        # Not implemented yet
        "loose_rock_score":
            None,

        "vision_prediction":
            result["predicted_class"]
    }