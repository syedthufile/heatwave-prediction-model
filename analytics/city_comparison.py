import pandas as pd


def compare_cities(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("City", observed=True).agg(
        Average_Tmax=("Tmax", "mean"),
        Maximum_Tmax=("Tmax", "max"),
        Historical_Heatwaves=("Heatwave", "sum"),
    ).reset_index()
