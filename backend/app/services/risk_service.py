from pathlib import Path
import sys

import pandas as pd


PROJECT_ROOT = Path(
    __file__
).resolve().parents[3]


if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(
        0,
        str(PROJECT_ROOT)
    )


from ml.risk_engine import (
    load_risk_model,
    create_explainer,
    mineguard_risk_engine
)


print(
    "Loading MineGuard Risk Model..."
)


model, metadata, FEATURES = (
    load_risk_model(
        PROJECT_ROOT
    )
)


explainer = create_explainer(
    model
)


print(
    "MineGuard Risk Model loaded successfully"
)


def predict_risk(
    input_data: dict
):

    row = pd.Series(
        input_data
    )

    result = mineguard_risk_engine(
        row,
        model,
        FEATURES,
        explainer
    )

    return {
        "zone_id":
            result["zone_id"],

        "probability":
            float(
                result["probability"]
            ),

        "risk_percent":
            round(
                result["probability"]
                * 100,
                2
            ),

        "risk_level":
            result["risk_level"],

        "sensor_status":
            result["sensor_status"],

        "warning":
            result["warning"],

        "top_factors":
            result["top_factors"],

        "recommended_actions":
            result[
                "recommended_actions"
            ],

        "alert":
            result["alert"]
    }