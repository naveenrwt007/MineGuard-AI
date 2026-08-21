from app.services.risk_service import (
    predict_risk
)

from app.services.vision_service import (
    analyze_crack_image,
    analyze_surface_change
)


def multimodal_prediction(
    sensor_data,
    crack_image_path,
    before_image_path,
    after_image_path
):

    # --------------------------------
    # 1. Crack detection
    # --------------------------------

    crack_result = analyze_crack_image(
        crack_image_path
    )

    # --------------------------------
    # 2. Surface change detection
    # --------------------------------

    surface_result = analyze_surface_change(
        before_image_path,
        after_image_path
    )

    # --------------------------------
    # 3. Fuse visual evidence
    # --------------------------------

    fused_data = sensor_data.copy()

    fused_data["crack_score"] = (
        crack_result[
            "crack_probability"
        ]
    )

    fused_data["surface_change_score"] = (
        surface_result[
            "surface_change_score"
        ]
    )

    # loose_rock_score is currently
    # supplied by sensor/synthetic input.
    # No fake CV prediction is generated.

    # --------------------------------
    # 4. Final risk prediction
    # --------------------------------

    risk_result = predict_risk(
        fused_data
    )

    # --------------------------------
    # 5. Complete response
    # --------------------------------

    return {
        "zone_id":
            risk_result["zone_id"],

        "risk":
            risk_result,

        "vision": {
            "crack":
                crack_result,

            "surface_change":
                surface_result
        },

        "fusion": {
            "crack_score_used":
                crack_result[
                    "crack_probability"
                ],

            "surface_change_score_used":
                surface_result[
                    "surface_change_score"
                ],

            "loose_rock_score_used":
                fused_data[
                    "loose_rock_score"
                ]
        }
    }