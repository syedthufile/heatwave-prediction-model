import pandas as pd


def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    cleaned = df.copy()
    original_rows = len(cleaned)
    cleaned["Date"] = pd.to_datetime(cleaned["Date"], errors="coerce") if "Date" in cleaned else cleaned
    cleaned = cleaned.dropna(subset=["Date", "City"]) if {"Date", "City"}.issubset(cleaned.columns) else cleaned
    cleaned = cleaned.drop_duplicates()
    if {"Tmax", "Tmin"}.issubset(cleaned.columns):
        cleaned = cleaned.dropna(subset=["Tmax", "Tmin"])
    log = {
        "original_rows": original_rows,
        "rows_after_cleaning": len(cleaned),
        "rows_removed": original_rows - len(cleaned),
        "missing_id_values_preserved": int(cleaned["_id"].isna().sum()) if "_id" in cleaned else None,
        "invalid_tmin_gt_tmax_preserved": int((cleaned["Tmin"] > cleaned["Tmax"]).sum()) if {"Tmax", "Tmin"}.issubset(cleaned) else None,
    }
    return cleaned.reset_index(drop=True), log
