def calculate_exposure(data):
    """
    Software-based Radiation Exposure Index (0–100)
    """

    score = 0

    # Usage duration
    score += data["usage_hours"] * 10

    # Device density
    score += data["connected_devices"] * 5

    # Connection type impact
    if data["connection_type"] == "hotspot":
        score += 20
    elif data["connection_type"] == "mobile":
        score += 15
    else:  # wifi
        score += 10

    # Night usage multiplier
    if data["night_usage"]:
        score *= 1.5

    return min(int(score), 100)
