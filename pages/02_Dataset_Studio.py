import io
import streamlit as st
import pandas as pd

from backend.services.dataset_service import DatasetService
from backend.services.preprocessing_service import PreprocessingService
from visualization.theme import apply_theme

st.set_page_config(page_title="Dataset Studio", layout="wide")
apply_theme()
st.title("Dataset Studio")
uploaded = st.file_uploader("Upload climate data", type=["csv", "xlsx"])
if uploaded:
    if uploaded.size > 100 * 1024 * 1024:
        st.error("Upload exceeds 100 MB.")
    else:
        suffix = ".csv" if uploaded.name.lower().endswith(".csv") else ".xlsx"
        path = f"data/sample/upload{suffix}"
        with open(path, "wb") as f:
            f.write(uploaded.getbuffer())
        df, quality = DatasetService().load(path)
        st.session_state["raw_df"] = df
        st.session_state["quality_report"] = quality
        processed, log = PreprocessingService().run(df)
        st.session_state["processed_df"] = processed
        st.session_state["processing_log"] = log
        st.success("Dataset loaded and preprocessing completed.")

if "raw_df" not in st.session_state:
    st.info("Upload a CSV or Excel file to begin.")
    st.stop()
df = st.session_state["raw_df"]
quality = st.session_state["quality_report"]
cols = st.columns(4)
for col, (label, value) in zip(cols, [
    ("Records", f"{quality['rows']:,}"),
    ("Columns", quality["columns"]),
    ("Missing values", quality["missing_values"]),
    ("Duplicate records", quality["duplicate_records"]),
]):
    col.metric(label, value)
st.subheader("Dataset preview")
st.dataframe(df.head(100), use_container_width=True)
st.subheader("Quality report")
st.json(quality)
st.download_button("Download source dataset", df.to_csv(index=False).encode(), "source_dataset.csv", "text/csv")
