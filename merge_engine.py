def merge_findings(intent, inspection, thermal):

    result = {
        "observations": [],
        "inspection_indicators": [],
        "thermal_indicators": [],
        "possible_causes": [],
        "conflicts": [],
        "missing_information": []
    }

    # Observations
    for s in intent.get("symptoms", []):
        result["observations"].append(s)

    # Inspection
    if inspection:
        if inspection.visible_cracks:
            result["inspection_indicators"].append("Visible cracks observed")
        if inspection.surface_damage:
            result["inspection_indicators"].append("Surface damage observed")
    else:
        result["missing_information"].append("Inspection data not available")

    # Thermal / sensor
    if thermal:
        if thermal.moisture_level:
            result["thermal_indicators"].append(
                f"Moisture level: {thermal.moisture_level}"
            )
    else:
        result["missing_information"].append("Thermal data not available")

    category = intent.get("issue_category", "").lower()

    # -------- Category driven logic --------

    if category == "waterproofing":
        if inspection and inspection.visible_cracks and thermal and thermal.moisture_level == "high":
            result["possible_causes"].append(
                "Water ingress through cracks or external surfaces"
            )

    elif category == "structural":
        if inspection and inspection.visible_cracks:
            result["possible_causes"].append(
                "Possible structural or material movement"
            )

    elif category == "plumbing":
        if thermal and thermal.moisture_level == "high":
            result["possible_causes"].append(
                "Potential concealed plumbing leakage"
            )

    elif category in ["finishing / painting", "finishing"]:
        if inspection and inspection.surface_damage:
            result["possible_causes"].append(
                "Surface preparation or adhesion issue"
            )

    else:
        result["possible_causes"].append(
            "Cause cannot be determined with current information"
        )

    # Conflict example
    if inspection and thermal:
        if not inspection.visible_cracks and thermal.moisture_level == "high":
            result["conflicts"].append(
                "High moisture detected without visible surface damage"
            )

    return result
def compute_confidence(merged):

    if merged["conflicts"]:
        return "Low"

    if (
        merged["inspection_indicators"]
        and merged["thermal_indicators"]
    ):
        return "High"

    if merged["inspection_indicators"] or merged["thermal_indicators"]:
        return "Medium"

    return "Low"
