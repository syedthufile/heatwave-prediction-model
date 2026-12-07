import pandas as pd


def assess_risk(probability: float, temperature_anomaly: float) -> dict:
    probability = max(0.0, min(1.0, probability))
    if probability >= 0.80:
        category = "Extreme"
    elif probability >= 0.60:
        category = "Very High"
    elif probability >= 0.40:
        category = "High"
    elif probability >= 0.20:
        category = "Moderate"
    else:
        category = "Low"
    return {
        "probability": probability,
        "temperature_anomaly": temperature_anomaly,
        "risk_category": category,
    }
