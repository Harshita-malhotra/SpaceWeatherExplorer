import streamlit as st
import os
import base64
import plotly.express as px
import plotly.graph_objects as go
from datetime import date, timedelta
from utils import fetch_power, sample_fallback  

st.title("☀️ Solar Radiation Dashboard")


def get_image_path(filename):
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return os.path.join(dir_path, filename)

image_path = get_image_path("solar.jpeg")
with open(image_path, "rb") as f:
    img_data = f.read()
img_base64 = base64.b64encode(img_data).decode()

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpeg;base64,{img_base64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)


end = date.today()
start = end - timedelta(days=6)

try:
    df_all = fetch_power(lat=28.6, lon=77.2, start=start, end=end)
except Exception:
    df_all = sample_fallback(start, end)


df_solar = df_all[["Date", "Solar Radiation (MJ/m²)"]]


if "Temperature (°C)" in df_all.columns:
    df_temp = df_all[["Date", "Temperature (°C)"]]
else:
    df_temp = sample_fallback(start, end)[["Date", "Temperature (°C)"]]

df = df_solar.merge(df_temp, on="Date", how="inner")

avg_val = df["Solar Radiation (MJ/m²)"].mean().round(2)
max_val = df["Solar Radiation (MJ/m²)"].max().round(2)
min_val = df["Solar Radiation (MJ/m²)"].min().round(2)

st.markdown("###  Quick Stats")
col1, col2, col3 = st.columns(3)
col1.metric("Average", f"{avg_val} MJ/m²")
col2.metric("Max", f"{max_val} MJ/m²")
col3.metric("Min", f"{min_val} MJ/m²")

fig_line = px.line(
    df, x="Date", y="Solar Radiation (MJ/m²)", markers=True,
    title="Daily Solar Radiation Trend"
)
st.plotly_chart(fig_line, use_container_width=True)

fig_bar = px.bar(
    df, x="Date", y="Solar Radiation (MJ/m²)",
    title="Solar Radiation Distribution (Last 7 Days)",
    text_auto=True
)
st.plotly_chart(fig_bar, use_container_width=True)


fig_dual = go.Figure()
fig_dual.add_trace(
    go.Scatter(
        x=df["Date"], y=df["Solar Radiation (MJ/m²)"],
        name="Solar Radiation (MJ/m²)", mode="lines+markers",
        line=dict(color="orange")
    )
)
fig_dual.add_trace(
    go.Scatter(
        x=df["Date"], y=df["Temperature (°C)"],
        name="Temperature (°C)", mode="lines+markers",
        line=dict(color="blue")
    )
)

fig_dual.update_layout(
    title="Solar Radiation vs Temperature",
    yaxis=dict(title="Solar Radiation (MJ/m²)", side="left"),
    yaxis2=dict(title="Temperature (°C)", overlaying="y", side="right"),
    legend=dict(x=0.1, y=1.1, orientation="h")
)
st.plotly_chart(fig_dual, use_container_width=True)


max_day = df.loc[df["Solar Radiation (MJ/m²)"].idxmax()]
st.info(f"Highest solar radiation recorded on **{max_day['Date'].date()}**: **{max_day['Solar Radiation (MJ/m²)']} MJ/m²**")
