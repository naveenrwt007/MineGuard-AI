def generate_alert(risk_level, zone_id):

    if risk_level == "CRITICAL":

        return {
            "alert": True,
            "priority": "P1",
            "message": (
                f"CRITICAL rockfall risk detected "
                f"in {zone_id}"
            )
        }

    elif risk_level == "HIGH":

        return {
            "alert": True,
            "priority": "P2",
            "message": (
                f"HIGH rockfall risk detected "
                f"in {zone_id}"
            )
        }

    elif risk_level == "MODERATE":

        return {
            "alert": True,
            "priority": "P3",
            "message": (
                f"MODERATE risk detected in "
                f"{zone_id}. Increase monitoring."
            )
        }

    return {
        "alert": False,
        "priority": None,
        "message": "No immediate alert required"
    }