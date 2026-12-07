import pandas as pd


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy().sort_values(["City", "Date"]).reset_index(drop=True)
    out["Temperature_Range"] = out["Tmax"] - out["Tmin"] if {"Tmax", "Tmin"}.issubset(out) else pd.NA
    if "Tmax" in out:
        out["Tmax_7day_avg"] = out.groupby("City", observed=True)["Tmax"].transform(lambda s: s.shift(1).rolling(7, min_periods=1).mean())
        out["Tmax_30day_avg"] = out.groupby("City", observed=True)["Tmax"].transform(lambda s: s.shift(1).rolling(30, min_periods=1).mean())
        out["Previous_Day_Tmax"] = out.groupby("City", observed=True)["Tmax"].shift(1)
        out["Previous_Week_Tmax"] = out.groupby("City", observed=True)["Tmax"].shift(7)
    if "Tmin" in out:
        out["Tmin_7day_avg"] = out.groupby("City", observed=True)["Tmin"].transform(lambda s: s.shift(1).rolling(7, min_periods=1).mean())
        out["Tmin_30day_avg"] = out.groupby("City", observed=True)["Tmin"].transform(lambda s: s.shift(1).rolling(30, min_periods=1).mean())
    if "Tmax" in out:
        city_avg = out.groupby("City", observed=True)["Tmax"].transform("mean")
        out["Temperature_Deviation"] = out["Tmax"] - city_avg
        out["Monthly_Temperature_Deviation"] = out.groupby(["City", "Month"], observed=True)["Tmax"].transform(
            lambda s: s.shift(1).expanding().mean().rsub(s)
        )
    if "Rain" in out:
        out["Rainfall_Anomaly"] = out["Rain"] - out.groupby("City", observed=True)["Rain"].transform("mean")
    if "Tmax" in out:
        hot_threshold = out.groupby("City", observed=True)["Tmax"].transform(
            lambda s: s.quantile(0.90)
        )
        hot_today = out["Tmax"].ge(hot_threshold)
        out["Consecutive_Hot_Days"] = hot_today.groupby(out["City"], observed=True).apply(
            lambda s: s.groupby((~s).cumsum()).cumsum()
        ).reset_index(level=0, drop=True)
    return out
