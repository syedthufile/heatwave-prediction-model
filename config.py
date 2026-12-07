from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
SAMPLE_DATA_DIR = DATA_DIR / "sample"
ARTIFACT_DIR = BASE_DIR / "artifacts"
MODEL_DIR = ARTIFACT_DIR / "models"
METRIC_DIR = ARTIFACT_DIR / "metrics"
METADATA_DIR = ARTIFACT_DIR / "metadata"

DEFAULT_RAW_DATA = RAW_DATA_DIR / "final_temperature_dataset.csv"
DEFAULT_PROCESSED_DATA = PROCESSED_DATA_DIR / "processed_temperature.parquet"
RANDOM_SEED = 42
MAX_UPLOAD_MB = 100

COLORS = {
    "background": "#F7F7F2",
    "surface": "#FFFFFF",
    "text": "#202522",
    "secondary": "#70766F",
    "sage": "#758875",
    "terracotta": "#D58C63",
    "border": "#E8EAE4",
    "subtle": "#F0F1EB",
    "warning": "#C66B4B",
    "success": "#66836A",
}
