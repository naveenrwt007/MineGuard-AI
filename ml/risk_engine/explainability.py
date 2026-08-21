import numpy as np
import pandas as pd
import shap


FEATURE_LABELS = {

    "slope_deg":
        "Steep slope angle",

    "elevation_m":
        "Elevation",

    "aspect_deg":
        "Slope aspect",

    "rainfall_mm_h":
        "Current rainfall",

    "rainfall_6h_mm":
        "6-hour rainfall",

    "rainfall_24h_mm":
        "24-hour rainfall",

    "temperature_c":
        "Temperature",

    "vibration_g":
        "Ground vibration",

    "displacement_mm":
        "Slope displacement",

    "displacement_rate_mm_h":
        "Rapid displacement",

    "strain_microstrain":
        "Rock strain",

    "pore_pressure_kpa":
        "Pore pressure",

    "crack_score":
        "Crack severity",

    "surface_change_score":
        "Surface deterioration",

    "loose_rock_score":
        "Loose rock evidence",

    "sensor_quality":
        "Sensor quality"
}


def create_explainer(model):
    return shap.TreeExplainer(model)


def explain_prediction_shap(
    explainer,
    row,
    features,
    top_n=5
):

    sample = pd.DataFrame([
        row[features]
    ])

    shap_values = explainer.shap_values(
        sample
    )

    if isinstance(shap_values, list):

        values = shap_values[1][0]

    else:

        arr = np.array(shap_values)

        if arr.ndim == 3:

            values = arr[0, :, 1]

        elif arr.ndim == 2:

            values = arr[0]

        else:

            values = arr

    explanation = []

    for feature, shap_value in zip(
        features,
        values
    ):

        if shap_value > 0:

            explanation.append({
                "feature":
                    feature,

                "label":
                    FEATURE_LABELS.get(
                        feature,
                        feature
                    ),

                "value":
                    float(row[feature]),

                "shap_value":
                    float(shap_value)
            })

    explanation = sorted(
        explanation,
        key=lambda x: x["shap_value"],
        reverse=True
    )

    return explanation[:top_n]