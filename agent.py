from exposure import calculate_exposure
from history import save_daily_exposure

def ai_agent(data):
    exposure_index = calculate_exposure(data)
    save_daily_exposure(exposure_index)

    risks = []
    actions = []

    if data["night_usage"]:
        risks.append("High exposure during sleep hours")
        actions.append("Schedule Wi-Fi off during night")

    if data["connected_devices"] > 3:
        risks.append("Too many connected devices")
        actions.append("Disconnect unused devices")

    if exposure_index >= 70:
        risk_level = "High"
        recommendation = (
            "Your digital exposure is high. Reduce late-night usage, "
            "limit hotspot usage, and disconnect unused devices."
        )
    elif exposure_index >= 40:
        risk_level = "Medium"
        recommendation = (
            "Your exposure is moderate. Take regular breaks and "
            "reduce continuous connectivity."
        )
    else:
        risk_level = "Low"
        recommendation = "Your digital usage habits are healthy."

    return {
        "exposure_index": exposure_index,
        "risk_level": risk_level,
        "identified_risks": risks,
        "recommended_actions": actions,
        "ai_recommendation": recommendation
    }
