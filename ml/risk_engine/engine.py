from .predictor import (
    predict_probability
)

from .explainability import (
    explain_prediction_shap
)

from .decision import (
    classify_risk,
    recommended_action,
    sensor_health_status,
    sensor_warning
)

from .alerts import (
    generate_alert
)


def mineguard_risk_engine(
    row,
    model,
    features,
    explainer
):

    probability = predict_probability(
        model,
        row,
        features
    )

    risk_level = classify_risk(
        probability
    )

    sensor_status = sensor_health_status(
        row["sensor_quality"]
    )

    warning = sensor_warning(
        sensor_status
    )

    top_factors = explain_prediction_shap(
        explainer,
        row,
        features
    )

    actions = recommended_action(
        risk_level
    )

    alert = generate_alert(
        risk_level,
        row["zone_id"]
    )

    return {

        "zone_id":
            row["zone_id"],

        "timestamp":
            row.get(
                "timestamp",
                None
            ),

        "probability":
            probability,

        "risk_level":
            risk_level,

        "sensor_status":
            sensor_status,

        "warning":
            warning,

        "top_factors":
            top_factors,

        "recommended_actions":
            actions,

        "alert":
            alert
    }