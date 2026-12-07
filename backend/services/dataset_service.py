from pathlib import Path

import pandas as pd

from preprocessing.loader import load_dataset
from preprocessing.validator import data_quality_report


class DatasetService:
    def load(self, source: str | Path) -> tuple[pd.DataFrame, dict]:
        df = load_dataset(source)
        return df, data_quality_report(df)
