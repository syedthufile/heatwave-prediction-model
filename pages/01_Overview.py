import pandas as pd
import streamlit as st

from visualization.theme import apply_theme
from visualization.charts import bar_chart, line_chart

st.set_page_config(page_title="Overview | HEATWAVE", layout="wide")
apply_theme()
st.title("Climate intelligence overview")
if "raw_df" not in st.session_state:
    st.info("Open the main app to load the primary dataset.")
    st.stop()

raw = st.session_state["raw_df"]
df = st.session_state["processed_df"]
quality = st.session_state["quality_report"]
c1,c2,c3,c4 = st.columns(4)
c1.metric("Observations", f"{len(raw):,}")
c2.metric("Supported cities", raw["City"].nunique())
c3.metric("Historical coverage", f"{pd.to_datetime(raw['Date']).dt.year.min()}–{pd.to_datetime(raw['Date']).dt.year.max()}")
c4.metric("Heatwave observations", f"{int(raw['Heatwave'].sum()):,}")

annual = df.groupby(df["Date"].dt.year)["Tavg"].mean().reset_index(name="Average temperature")
city = df.groupby("City", observed=True).agg(Average_Tmax=("Tmax","mean"), Heatwaves=("Heatwave","sum")).reset_index()
left, right = st.columns(2)
left.plotly_chart(line_chart(annual, "Date", "Average temperature", "Annual average temperature"), use_container_width=True)
right.plotly_chart(bar_chart(city, "City", "Heatwaves", "Historical heatwave observations", "#D58C63"), use_container_width=True)
st.caption(f"Data quality: {quality['completeness_percent']}% complete • {quality['duplicate_records']} duplicate records • {quality['invalid_temperatures']} invalid-temperature findings")
