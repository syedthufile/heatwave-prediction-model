import pandas as pd


def reconstruct_exploratory_labels(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "Tmax" not in out:
        return out
    city_threshold = out.groupby("City", observed=True)["Tmax"].transform(lambda s: s.quantile(0.90))
    rebuilt = out["Tmax"].ge(city_threshold).astype(int)
    out["Heatwave_Rebuilt"] = rebuilt
    out["Severity_Rebuilt"] = "Normal"
    out.loc[rebuilt.eq(1) & out["Tmax"].ge(out["Tmax"].quantile(0.95)), "Severity_Rebuilt"] = "High"
    out.loc[rebuilt.eq(1) & out["Tmax"].ge(out["Tmax"].quantile(0.99)), "Severity_Rebuilt"] = "Extreme"
    out["Heatwave_Confidence"] = (out["Tmax"] - city_threshold).clip(lower=0) / city_threshold.clip(lower=1)
    out["Label_Method"] = "Exploratory city-specific 90th percentile of Tmax"
    out["Label_Quality_Flag"] = "Not official IMD classification; station normals unavailable"
    return out
