import streamlit as st

from visualization.maps import city_map
from visualization.theme import apply_theme

st.set_page_config(page_title="Climate Map", layout="wide")
apply_theme()
st.title("India climate map")
if "processed_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()
st.plotly_chart(city_map(st.session_state["processed_df"]), use_container_width=True)
