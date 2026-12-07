from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.holtwinters import Holt


@dataclass
class ForecastResult:
    historical: pd.DataFrame
    projection: pd.DataFrame
    model_name: str
    validation_mae: float
    limitations: str


def forecast_temperature(
    df: pd.DataFrame,
    city: str,
    horizon: int = 10,
    variable: str = "Tmax",
    baseline_years: int = 30,
    model_name: str = "Linear Trend",
) -> ForecastResult:
    if variable not in df.columns:
        raise ValueError(f"{variable} is not available")
    city_data = df[df["City"].eq(city)].copy()
    city_data["Date"] = pd.to_datetime(city_data["Date"], errors="coerce")
    city_data["Year"] = city_data["Date"].dt.year
    annual = city_data.groupby("Year", observed=True)[variable].mean().reset_index()
    annual = annual.sort_values("Year")
    if len(annual) < 4:
        raise ValueError("Insufficient annual observations for forecasting")
    if baseline_years:
        annual = annual.tail(baseline_years)
    X = annual[["Year"]].to_numpy(dtype=float)
    y = annual[variable].astype(float)
    split = max(1, int(len(annual) * 0.8))
    if model_name == "ARIMA":
        validation_model = ARIMA(y.iloc[:split], order=(1, 1, 0)).fit()
        predictions = np.asarray(validation_model.forecast(steps=len(y.iloc[split:])), dtype=float)
    elif model_name == "Holt Trend":
        validation_model = Holt(y.iloc[:split], initialization_method="estimated").fit()
        predictions = np.asarray(validation_model.forecast(steps=len(y.iloc[split:])), dtype=float)
    else:
        model_name = "Linear Trend"
        validation_model = LinearRegression().fit(X[:split], y.iloc[:split])
        predictions = validation_model.predict(X[split:])
    validation = y.iloc[split:].to_numpy()
    mae = float(np.mean(np.abs(validation - predictions))) if len(validation) else float("nan")

    last_year = int(annual["Year"].max())
    future_years = np.arange(last_year + 1, last_year + horizon + 1)
    if model_name == "ARIMA":
        model = ARIMA(y, order=(1, 1, 0)).fit()
        projected = np.asarray(model.forecast(steps=horizon), dtype=float)
        residual = np.asarray(y - model.fittedvalues, dtype=float)
    elif model_name == "Holt Trend":
        model = Holt(y, initialization_method="estimated").fit()
        projected = np.asarray(model.forecast(steps=horizon), dtype=float)
        residual = np.asarray(y - model.fittedvalues, dtype=float)
    else:
        model = LinearRegression().fit(X, y)
        projected = model.predict(future_years.reshape(-1, 1))
        residual = y.to_numpy() - model.predict(X)
    sigma = float(np.std(residual, ddof=1)) if len(residual) > 1 else float(np.std(residual))
    interval = 1.96 * sigma * np.sqrt(1 + np.arange(1, horizon + 1) / max(len(y), 1))
    result = pd.DataFrame({
        "Year": future_years,
        "Projected_Temperature": projected,
        "Lower_95": projected - interval,
        "Upper_95": projected + interval,
        "Variable": variable,
        "City": city,
        "Forecast_Type": "Historical statistical extrapolation",
    })
    return ForecastResult(
        historical=annual.rename(columns={variable: "Historical_Temperature"}),
        projection=result,
        model_name=model_name,
        validation_mae=mae,
        limitations=(
            "This is a statistical extrapolation of historical observations. "
            "It does not model greenhouse-gas scenarios, urbanization, land use, or exact future daily events."
        ),
    )
