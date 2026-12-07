import pandas as pd


def detect_temperature_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    if "Tmax" not in df:
        return pd.DataFrame()
    thresholds = df.groupby("City", observed=True)["Tmax"].transform(
        lambda s: s.quantile(0.99)
    )
    return df[df["Tmax"].ge(thresholds)].copy()
