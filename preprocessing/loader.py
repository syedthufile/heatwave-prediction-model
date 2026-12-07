from pathlib import Path
from typing import Union

import pandas as pd


def load_dataset(source: Union[str, Path]) -> pd.DataFrame:
    path = Path(source)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    raise ValueError("Unsupported dataset format. Use CSV or XLSX.")
