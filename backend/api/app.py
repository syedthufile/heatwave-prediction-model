from fastapi import FastAPI, UploadFile, File, HTTPException

from backend.services.dataset_service import DatasetService
from backend.services.preprocessing_service import PreprocessingService
from backend.services.forecast_service import ForecastService

app = FastAPI(title="HEATWAVE MASTER AI API")


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/dataset/upload")
async def upload(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".csv", ".xlsx")):
        raise HTTPException(400, "Use CSV or XLSX")
    temp = f"data/sample/{file.filename}"
    content = await file.read()
    if len(content) > 100 * 1024 * 1024:
        raise HTTPException(413, "File exceeds 100 MB")
    with open(temp, "wb") as output:
        output.write(content)
    df, quality = DatasetService().load(temp)
    return {"summary": quality}


@app.post("/api/preprocessing/run")
def preprocess():
    df, _ = DatasetService().load("data/raw/final_temperature_dataset.csv")
    processed, log = PreprocessingService().run(df)
    return {"rows": len(processed), "processing": log}


@app.post("/api/forecast/temperature")
def forecast(city: str, horizon: int = 10, variable: str = "Tmax", baseline_years: int = 30, model_name: str = "Linear Trend"):
    if horizon not in (10, 15):
        raise HTTPException(422, "Horizon must be 10 or 15")
    df, _ = DatasetService().load("data/raw/final_temperature_dataset.csv")
    result = ForecastService().run(df, city, horizon, variable, baseline_years, model_name)
    return result.projection.to_dict(orient="records")
