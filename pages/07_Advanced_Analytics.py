import streamlit as st
import pandas as pd

from analytics.city_comparison import compare_cities
from analytics.seasonal import seasonal_temperature
from visualization.theme import apply_theme
from visualization.charts import line_chart

st.set_page_config(page_title="Advanced Analytics", layout="wide")
apply_theme()
st.title("Advanced analytics")
if "processed_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()
df = st.session_state["processed_df"]
city = st.selectbox("City", sorted(df["City"].dropna().unique()))
subset = df[df["City"].eq(city)].sort_values("Date")
monthly = subset.groupby(subset["Date"].dt.to_period("M").astype(str))["Tavg"].mean().reset_index(name="Average temperature")
st.plotly_chart(line_chart(monthly, "Date", "Average temperature", f"{city} monthly average temperature"), use_container_width=True)
left,right = st.columns(2)
left.subheader("City comparison")
left.dataframe(compare_cities(df), use_container_width=True)
right.subheader("Seasonal temperature")
right.dataframe(seasonal_temperature(df[df["City"].eq(city)]), use_container_width=True)
