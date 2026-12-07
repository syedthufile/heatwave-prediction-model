import streamlit as st

from visualization.theme import apply_theme

st.set_page_config(page_title="Methodology", layout="wide")
apply_theme()
st.title("Methodology and limitations")
st.markdown("""
### Dataset provenance
The primary source is `final_temperature_dataset.csv`, containing Indian-city historical observations.

### Data quality
The original file is never overwritten. Missing `_id` values and rolling averages are preserved, while quality findings are reported explicitly.

### Heatwave labels
Official IMD station normals were not supplied. Reconstructed heatwave labels are therefore exploratory city-specific 90th-percentile Tmax classifications, not official heatwave declarations.

### Feature engineering
Lag and rolling features use shifted observations. Target leakage is avoided by restricting lag features to information available before the current row.

### Forecasting
Forecast outputs are linear statistical extrapolations of historical annual averages. They do not represent greenhouse-gas scenarios and should not be interpreted as exact future daily temperatures.

### Validation
Models use chronological splits and report real validation metrics. Insufficient or imbalanced data must be interpreted with caution.
""")
