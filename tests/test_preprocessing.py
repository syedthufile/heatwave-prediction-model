import pandas as pd

from backend.services.preprocessing_service import PreprocessingService


def test_preprocessing_preserves_source_rows_for_valid_core_data():
    df = pd.DataFrame({
        "Date": ["2024-01-01","2024-01-02","2024-01-03"],
        "City": ["Delhi"] * 3,
        "Tmax": [30.0,31.0,32.0],
        "Tmin": [20.0,21.0,22.0],
        "Rain": [0.0,1.0,0.0],
        "Month": [1,1,1],
    })
    processed, log = PreprocessingService().run(df)
    assert "Heatwave_Rebuilt" in processed
    assert len(processed) == 3
    assert log["original_rows"] == 3
