import streamlit as st
import pandas as pd

from prediction.heatwave_risk import assess_risk
from visualization.theme import apply_theme

st.set_page_config(page_title="Heatwave Risk", layout="wide")
apply_theme()
st.title("Heatwave prediction")
if "processed_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()
df = st.session_state["processed_df"]
city = st.selectbox("City", sorted(df["City"].dropna().unique()))
subset = df[df["City"].eq(city)].sort_values("Date")
historical_rate = float(subset["Heatwave_Rebuilt"].mean()) if "Heatwave_Rebuilt" in subset else 0.0
latest = subset.iloc[-1]
anomaly = float(latest["Temperature_Deviation"]) if "Temperature_Deviation" in subset else 0.0
risk = assess_risk(historical_rate, anomaly)
c1,c2,c3 = st.columns(3)
c1.metric("Estimated exploratory risk", f"{risk['probability']:.1%}")
c2.metric("Risk category", risk["risk_category"])
c3.metric("Latest temperature anomaly", f"{risk['temperature_anomaly']:.2f} °C")
st.info("This estimate uses the exploratory reconstructed-label frequency and is not an official weather warning.")
