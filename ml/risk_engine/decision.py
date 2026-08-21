def classify_risk(probability):

    if probability < 0.25:
        return "LOW"

    elif probability < 0.50:
        return "MODERATE"

    elif probability < 0.75:
        return "HIGH"

    else:
        return "CRITICAL"


def recommended_action(risk_level):

    actions = {

        "LOW": [
            "Continue routine monitoring",
            "No immediate intervention required"
        ],

        "MODERATE": [
            "Increase monitoring frequency",
            "Schedule targeted slope inspection",
            "Review rainfall and sensor trends"
        ],

        "HIGH": [
            "Restrict non-essential access to the zone",
            "Conduct immediate geotechnical inspection",
            "Prepare equipment relocation"
        ],

        "CRITICAL": [
            "Restrict access immediately",
            "Move workers and equipment outside hazard zone",
            "Conduct urgent geotechnical inspection",
            "Activate site emergency response procedure"
        ]
    }

    return actions[risk_level]


def sensor_health_status(sensor_quality):

    if sensor_quality >= 0.85:
        return "HEALTHY"

    elif sensor_quality >= 0.65:
        return "DEGRADED"

    else:
        return "UNRELIABLE"


def sensor_warning(sensor_status):

    if sensor_status == "UNRELIABLE":

        return (
            "Low sensor reliability. "
            "Manual verification recommended."
        )

    elif sensor_status == "DEGRADED":

        return (
            "Some sensor readings may be unreliable. "
            "Use prediction with caution."
        )

    return None