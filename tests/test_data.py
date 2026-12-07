from pathlib import Path

from backend.services.dataset_service import DatasetService


def test_primary_dataset_shape():
    path = Path("data/raw/final_temperature_dataset.csv")
    if not path.exists():
        return
    df, quality = DatasetService().load(path)
    assert len(df) == 189028
    assert df["City"].nunique() == 7
    assert quality["rows"] == 189028
