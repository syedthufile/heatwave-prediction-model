import pandas as pd


def city_summary(df: pd.DataFrame, city: str) -> dict:
    subset = df[df["City"].eq(city)]
    return {
        "city": city,
        "observations": int(len(subset)),
        "average_tmax": float(subset["Tmax"].mean()) if "Tmax" in subset else None,
        "max_tmax": float(subset["Tmax"].max()) if "Tmax" in subset else None,
        "heatwave_count": int(subset["Heatwave"].sum()) if "Heatwave" in subset else None,
    }
