import pandas as pd
import plotly.express as px

CITY_COORDS = {
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Delhi": (28.6139, 77.2090),
    "Hyderabad": (17.3850, 78.4867),
    "Kolkata": (22.5726, 88.3639),
    "Mumbai": (19.0760, 72.8777),
    "Pune": (18.5204, 73.8567),
}


def city_map(df: pd.DataFrame):
    rows = []
    for city, group in df.groupby("City"):
        if city not in CITY_COORDS:
            continue
        lat, lon = CITY_COORDS[city]
        rows.append({
            "City": city,
            "lat": lat,
            "lon": lon,
            "Average_Tmax": float(group["Tmax"].mean()),
            "Historical_Heatwaves": int(group["Heatwave"].sum()) if "Heatwave" in group else 0,
        })
    map_df = pd.DataFrame(rows)
    fig = px.scatter_geo(
        map_df,
        lat="lat",
        lon="lon",
        color="Average_Tmax",
        size="Historical_Heatwaves",
        hover_name="City",
        scope="asia",
        template="plotly_white",
        color_continuous_scale=["#758875", "#D58C63", "#C66B4B"],
    )
    fig.update_geos(fitbounds="locations", visible=True, showcountries=True, lataxis_range=[5, 38], lonaxis_range=[67, 98])
    return fig
