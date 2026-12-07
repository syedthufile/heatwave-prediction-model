import streamlit as st

from config import DEFAULT_RAW_DATA
from backend.services.dataset_service import DatasetService
from backend.services.preprocessing_service import PreprocessingService
from visualization.theme import apply_theme

st.set_page_config(
    page_title="HEATWAVE MASTER AI",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()


@st.cache_data(show_spinner="Loading climate observations...")
def load_primary_dataset():
    if not DEFAULT_RAW_DATA.exists():
        return None, {}
    raw, quality = DatasetService().load(DEFAULT_RAW_DATA)
    processed, log = PreprocessingService().run(raw)
    return raw, {"raw": raw, "processed": processed, "quality": quality, "processing_log": log}


raw, data = load_primary_dataset()
if "raw" not in data:
    st.error("The primary climate dataset was not found. Upload a dataset in Dataset Studio.")
else:
    st.session_state.setdefault("raw_df", raw)
    st.session_state.setdefault("processed_df", data["processed"])
    st.session_state.setdefault("quality_report", data["quality"])
    st.session_state.setdefault("processing_log", data["processing_log"])

with st.sidebar:
    st.markdown("### HEATWAVE")
    st.caption("MASTER AI")
    st.markdown("---")
    st.page_link("app.py", label="Overview")
    st.page_link("pages/02_Dataset_Studio.py", label="Dataset Studio")
    st.page_link("pages/03_Preprocessing_Studio.py", label="Preprocessing")
    st.page_link("pages/04_Model_Lab.py", label="Model Lab")
    st.page_link("pages/05_Heatwave_Prediction.py", label="Heatwave Risk")
    st.page_link("pages/06_Climate_Map.py", label="Climate Map")
    st.page_link("pages/07_Advanced_Analytics.py", label="Analytics")
    st.page_link("pages/08_Forecast_Center.py", label="Forecast Center")
    st.page_link("pages/09_Report_Center.py", label="Reports")
    st.page_link("pages/10_Methodology.py", label="Methodology")

if not raw is None:
    df = st.session_state["processed_df"]
    st.title("Climate intelligence overview")
    st.caption("Historical observations • Exploratory reconstructed labels • Statistical forecasts")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Observations", f"{len(raw):,}")
    with c2:
        st.metric("Cities", f"{raw['City'].nunique()}")
    with c3:
        import pandas as pd
        date_min = pd.to_datetime(raw["Date"], errors="coerce").dt.year.min()
        date_max = pd.to_datetime(raw["Date"], errors="coerce").dt.year.max()
        st.metric("Coverage", f"{date_min} – {date_max}")
    with c4:
        st.metric("Historical heatwaves", f"{int(raw['Heatwave'].sum()) if 'Heatwave' in raw else 0:,}")

    import pandas as pd
    annual = df.copy()
    annual["Date"] = pd.to_datetime(annual["Date"], errors="coerce")
    annual = annual.groupby(annual["Date"].dt.year)["Tavg"].mean().reset_index(name="Average temperature")
    from visualization.charts import line_chart
    st.plotly_chart(line_chart(annual, "Date", "Average temperature", "Annual average temperature"), use_container_width=True)
