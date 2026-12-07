# HEATWAVE MASTER AI

**Intelligence for a Hotter Tomorrow**

A modular Indian climate intelligence platform for historical analysis, exploratory heatwave classification, model comparison, and transparent 10-year/15-year statistical temperature extrapolation.

## Features

- Premium warm-light Streamlit interface
- CSV and Excel dataset upload
- Data quality reporting and preprocessing
- Exploratory city-specific heatwave reconstruction
- Chronological model validation
- 10-year and 15-year forecast center
- India city map and analytical charts
- PDF report generation
- FastAPI optional API

## Screenshots

Captured from the running app using the supplied climate dataset.

| Overview | Dataset Studio |
| --- | --- |
| ![Climate overview](screenshots/overview.png) | ![Dataset Studio](screenshots/dataset-studio.png) |

| Future forecast | India climate map |
| --- | --- |
| ![10-year future forecast](screenshots/forecast-center.png) | ![India city climate map](screenshots/climate-map.png) |

## Run locally

```powershell
py -3.12 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

The climate dataset is intentionally not committed. Upload your CSV/XLSX in **Dataset Studio** after starting the app. For local startup with the built-in dataset loader, place `final_temperature_dataset.csv` at `data/raw/final_temperature_dataset.csv`.

## Test

```powershell
pytest -q
```

## Streamlit Community Cloud

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create an app from `app.py` on the `main` branch.
3. Use Python 3.12 and `requirements.txt`.
4. Upload a dataset through Dataset Studio after the app starts. Private climate data and model artifacts are excluded from Git.

## Data and scientific limitations

User-supplied source data is never modified by the application. Data files and generated artifacts are excluded from this repository. The `_id` column, missing rolling averages, suspicious temperature observations, and duplicate labels are reported rather than silently removed.

The reconstructed heatwave label is an exploratory city-specific 90th-percentile `Tmax` classification because official IMD station normals were not supplied. It is not an official heatwave declaration.

Forecasts are historical statistical extrapolations. They do not model greenhouse-gas scenarios, urbanization, land use, or exact future daily events.
