import pandas as pd


def validate_schema(df: pd.DataFrame) -> dict:
    missing_required = [c for c in ("Date", "City", "Tmax", "Tmin") if c not in df.columns]
    return {"missing_required_columns": missing_required, "valid": not missing_required}


def data_quality_report(df: pd.DataFrame) -> dict:
    numeric = df.select_dtypes(include="number")
    invalid_temps = 0
    if "Tmax" in df.columns:
        invalid_temps += int((df["Tmax"] < -10).sum() + (df["Tmax"] > 60).sum())
    if "Tmin" in df.columns:
        invalid_temps += int((df["Tmin"] < -10).sum() + (df["Tmin"] > 60).sum())
    if {"Tmax", "Tmin"}.issubset(df.columns):
        invalid_temps += int((df["Tmin"] > df["Tmax"]).sum())
    date_values = pd.to_datetime(df["Date"], errors="coerce") if "Date" in df.columns else pd.Series(dtype="datetime64[ns]")
    return {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_records": int(df.duplicated().sum()),
        "invalid_temperatures": int(invalid_temps),
        "date_min": str(date_values.min().date()) if date_values.notna().any() else None,
        "date_max": str(date_values.max().date()) if date_values.notna().any() else None,
        "cities": sorted(df["City"].dropna().unique().tolist()) if "City" in df.columns else [],
        "completeness_percent": round(float((1 - df.isna().sum().sum() / max(df.size, 1)) * 100), 2),
        "numeric_outliers_iqr": int(sum(
            int((((numeric[name] < numeric[name].quantile(.25) - 1.5 * (numeric[name].quantile(.75) - numeric[name].quantile(.25))) |
                  (numeric[name] > numeric[name].quantile(.75) + 1.5 * (numeric[name].quantile(.75) - numeric[name].quantile(.25)))).sum()))
            for name in numeric.columns
        )) if len(numeric.columns) else 0,
    }
