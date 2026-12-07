import streamlit as st
import plotly.graph_objects as go

from backend.services.forecast_service import ForecastService
from visualization.theme import apply_theme
from visualization.charts import line_chart

st.set_page_config(page_title="Forecast Center", layout="wide")
apply_theme()
st.title("10-year and 15-year forecast center")
if "processed_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()
df = st.session_state["processed_df"]
city = st.selectbox("City", sorted(df["City"].dropna().unique()))
horizon = st.select_slider("Forecast horizon", options=[10,15])
variable = st.selectbox("Temperature variable", ["Tmax","Tavg","Tmin"])
baseline = st.slider("Historical baseline (years)", 10, 74, 30)
model_name = st.selectbox("Forecast model", ["Linear Trend", "Holt Trend", "ARIMA"])
if st.button("Generate future prediction", type="primary"):
    try:
        result = ForecastService().run(df, city, horizon, variable, baseline, model_name)
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=result.historical["Year"], y=result.historical["Historical_Temperature"],
            mode="lines", name="Historical observations",
            line=dict(color="#758875", width=2),
        ))
        fig.add_trace(go.Scatter(
            x=result.projection["Year"], y=result.projection["Upper_95"],
            mode="lines", line=dict(width=0), showlegend=False, hoverinfo="skip",
        ))
        fig.add_trace(go.Scatter(
            x=result.projection["Year"], y=result.projection["Lower_95"],
            mode="lines", name="95% statistical interval",
            line=dict(width=0), fill="tonexty", fillcolor="rgba(213,140,99,0.18)",
        ))
        fig.add_trace(go.Scatter(
            x=result.projection["Year"], y=result.projection["Projected_Temperature"],
            mode="lines+markers", name="Future projection",
            line=dict(color="#D58C63", width=2, dash="dash"),
        ))
        fig.update_layout(
            title=f"{city} · historical and {horizon}-year {variable} outlook · {result.model_name}",
            xaxis_title="Year", yaxis_title="Temperature (°C)",
            template="plotly_white", paper_bgcolor="white", plot_bgcolor="white",
            margin=dict(l=20, r=20, t=55, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)
        end_value = float(result.projection.iloc[-1]["Projected_Temperature"])
        first_value = float(result.projection.iloc[0]["Projected_Temperature"])
        c1, c2, c3 = st.columns(3)
        c1.metric(f"Projected {variable} in {int(result.projection.iloc[-1]['Year'])}", f"{end_value:.1f} °C")
        c2.metric(f"Change across forecast", f"{end_value-first_value:+.2f} °C")
        c3.metric("Chronological holdout MAE", f"{result.validation_mae:.2f} °C")
        st.subheader("Forecast intervals")
        st.dataframe(result.projection, use_container_width=True)
        st.caption(result.limitations)
        st.download_button("Download forecast CSV", result.projection.to_csv(index=False).encode(), "temperature_forecast.csv", "text/csv")
    except ValueError as exc:
        st.error(str(exc))
