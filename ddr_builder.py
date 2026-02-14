from merge_engine import merge_findings, compute_confidence



def build_ddr(intent, merged):

    confidence = compute_confidence(merged)

    ddr = {
        "Observed symptoms": merged["observations"],
        "Inspection indicators": merged["inspection_indicators"],
        "Thermal / sensor indicators": merged["thermal_indicators"],
        "Probable causes": merged["possible_causes"],
        "Conflicts": merged["conflicts"],
        "Missing information": merged["missing_information"],
        "Confidence level": confidence
    }

    return ddr
