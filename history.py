import json
from datetime import date

FILE = "history.json"

def save_daily_exposure(exposure):
    today = str(date.today())

    try:
        with open(FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append({
        "date": today,
        "exposure": exposure
    })

    with open(FILE, "w") as f:
        json.dump(data, f)
