import pandas as pd


def seasonal_temperature(df: pd.DataFrame) -> pd.DataFrame:
    if "Season" not in df or "Tavg" not in df:
        return pd.DataFrame()
    return df.groupby(["City", "Season"], observed=True)["Tavg"].mean().reset_index()
