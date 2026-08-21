from pathlib import Path
import json
import joblib
import pandas as pd


def load_risk_model(project_root):
    project_root = Path(project_root)

    model_path = (
        project_root
        / "ml"
        / "models"
        / "risk_model_v1.joblib"
    )

    metadata_path = (
        project_root
        / "ml"
        / "models"
        / "risk_model_v1_metadata.json"
    )

    model = joblib.load(model_path)

    with open(metadata_path, "r") as f:
        metadata = json.load(f)

    features = metadata["features"]

    return model, metadata, features


def predict_probability(model, row, features):
    X = pd.DataFrame([
        row[features]
    ])

    probability = model.predict_proba(X)[0, 1]

    return float(probability)