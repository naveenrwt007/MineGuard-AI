from pathlib import Path
import sys


PROJECT_ROOT = (
    Path(__file__).resolve().parents[3]
)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(
        0,
        str(PROJECT_ROOT)
    )


from ml.vision import (
    load_crack_model,
    predict_crack,
    calculate_surface_change
)


print(
    "Loading MineGuard Vision Model..."
)

vision_model, vision_device = (
    load_crack_model(
        PROJECT_ROOT
    )
)

print(
    "MineGuard Vision Model loaded successfully"
)


def analyze_crack_image(
    image_path
):

    result = predict_crack(
        image_path,
        vision_model,
        vision_device
    )

    return {
        "predicted_class":
            result["predicted_class"],

        "crack_probability":
            float(
                result[
                    "crack_probability"
                ]
            ),

        "crack_percent":
            round(
                result[
                    "crack_probability"
                ] * 100,
                2
            ),

        "no_crack_probability":
            float(
                result[
                    "no_crack_probability"
                ]
            )
    }


def analyze_surface_change(
    before_path,
    after_path
):

    result = calculate_surface_change(
        before_path,
        after_path
    )

    return {
        "surface_change_score":
            float(
                result[
                    "surface_change_score"
                ]
            ),

        "surface_change_percent":
            round(
                result[
                    "surface_change_score"
                ] * 100,
                2
            ),

        "change_level":
            result[
                "change_level"
            ],

        "changed_area_ratio":
            float(
                result[
                    "changed_area_ratio"
                ]
            ),

        "changed_area_percent":
            round(
                result[
                    "changed_area_ratio"
                ] * 100,
                2
            ),

        "registration_inlier_ratio":
            float(
                result[
                    "registration_inlier_ratio"
                ]
            ),

        "valid_overlap":
            float(
                result[
                    "valid_overlap"
                ]
            ),

        "good_matches":
            int(
                result[
                    "good_matches"
                ]
            ),

        "inliers":
            int(
                result[
                    "inliers"
                ]
            )
    }