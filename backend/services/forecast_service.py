import pandas as pd

from prediction.temperature_forecast import forecast_temperature


class ForecastService:
    def run(self, df: pd.DataFrame, city: str, horizon: int, variable: str = "Tmax", baseline_years: int = 30, model_name: str = "Linear Trend"):
        return forecast_temperature(df, city, horizon, variable, baseline_years, model_name)
