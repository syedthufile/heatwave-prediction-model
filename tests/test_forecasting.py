import pandas as pd

from backend.services.forecast_service import ForecastService


def test_10_and_15_year_forecasts():
    rows = []
    for year in range(1980, 2025):
        rows.append({"Date": f"{year}-01-01", "City": "Delhi", "Tmax": 30 + (year-1980)*0.02, "Tmin": 20.0})
    df = pd.DataFrame(rows)
    service = ForecastService()
    ten = service.run(df, "Delhi", 10, "Tmax", 30)
    fifteen = service.run(df, "Delhi", 15, "Tmax", 30)
    assert len(ten.projection) == 10
    assert len(fifteen.projection) == 15


def test_arima_and_holt_forecast_models():
    rows = [{"Date": f"{year}-01-01", "City": "Delhi", "Tmax": 30 + (year-1980)*0.02} for year in range(1980, 2025)]
    df = pd.DataFrame(rows)
    for model_name in ("ARIMA", "Holt Trend"):
        result = ForecastService().run(df, "Delhi", 10, "Tmax", 30, model_name)
        assert result.model_name == model_name
        assert len(result.projection) == 10
