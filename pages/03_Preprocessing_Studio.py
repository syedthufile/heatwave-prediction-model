import streamlit as st
import pandas as pd

from preprocessing.validator import data_quality_report
from visualization.theme import apply_theme

st.set_page_config(page_title="Preprocessing Studio", layout="wide")
apply_theme()
st.title("Preprocessing Studio")
if "raw_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()

raw = st.session_state["raw_df"]
processed = st.session_state["processed_df"]
before, after = st.columns(2)
before.metric("Source records", len(raw))
after.metric("Processed records", len(processed))
st.subheader("Processing log")
st.json(st.session_state.get("processing_log", {}))
st.subheader("Original and reconstructed heatwave labels")
if {"Heatwave","Heatwave_Rebuilt"}.issubset(processed.columns):
    comparison = pd.DataFrame({
        "Original": processed["Heatwave"].value_counts(),
        "Rebuilt": processed["Heatwave_Rebuilt"].value_counts(),
    }).fillna(0)
    st.dataframe(comparison, use_container_width=True)
st.caption("Missing rolling values and Tmin > Tmax findings are preserved and surfaced; the source file is never overwritten.")
st.download_button("Download processed dataset", processed.to_parquet(index=False) if False else processed.to_csv(index=False).encode(),
                   "processed_climate.csv", "text/csv")
