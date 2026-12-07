import pandas as pd

from preprocessing.cleaning import clean_dataset
from preprocessing.feature_engineering import engineer_features
from preprocessing.heatwave_labels import reconstruct_exploratory_labels


class PreprocessingService:
    def run(self, df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
        cleaned, log = clean_dataset(df)
        rebuilt = reconstruct_exploratory_labels(cleaned)
        featured = engineer_features(rebuilt)
        return featured, log
