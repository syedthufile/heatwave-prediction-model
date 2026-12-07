from pathlib import Path
import streamlit as st

from reports.generator import generate_pdf_report
from visualization.theme import apply_theme

st.set_page_config(page_title="Report Center", layout="wide")
apply_theme()
st.title("Report Center")
if "raw_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()
raw = st.session_state["raw_df"]
quality = st.session_state["quality_report"]
if st.button("Generate PDF report"):
    path = Path("artifacts")/"heatwave_climate_report.pdf"
    result = generate_pdf_report(path, "HEATWAVE MASTER AI - Climate Report", {
        "Executive summary": f"{len(raw):,} observations across {raw['City'].nunique()} supported cities.",
        "Dataset information": f"Source: final_temperature_dataset.csv. Date coverage: {raw['Date'].min()} to {raw['Date'].max()}.",
        "Data quality": f"{quality['completeness_percent']}% complete; {quality['missing_values']} missing values; {quality['duplicate_records']} duplicates.",
        "Methodology": "Exploratory reconstructed labels use city-specific 90th-percentile Tmax thresholds. This is not an official IMD classification.",
        "Forecast limitations": "Long-term projections are historical statistical extrapolations, not climate scenarios or exact future daily forecasts.",
    })
    st.success("Report generated.")
    st.download_button("Download PDF", result.read_bytes(), "heatwave_climate_report.pdf", "application/pdf")
