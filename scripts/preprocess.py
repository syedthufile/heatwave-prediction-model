from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from config import DEFAULT_RAW_DATA, DEFAULT_PROCESSED_DATA
from backend.services.dataset_service import DatasetService
from backend.services.preprocessing_service import PreprocessingService


def main():
    raw, quality = DatasetService().load(DEFAULT_RAW_DATA)
    processed, log = PreprocessingService().run(raw)
    DEFAULT_PROCESSED_DATA.parent.mkdir(parents=True, exist_ok=True)
    processed.to_parquet(DEFAULT_PROCESSED_DATA, index=False)
    print({"quality": quality, "processing": log, "output": str(DEFAULT_PROCESSED_DATA)})


if __name__ == "__main__":
    main()
