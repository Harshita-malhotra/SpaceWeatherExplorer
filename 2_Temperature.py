from utils import fetch_nasa_data
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from datetime import date, timedelta


st.set_page_config(layout="wide")
st.title("🌡 Animated Temperature Trends")


st.sidebar.header("Select Date Range")
end = st.sidebar.date_input("End Date", date.today())
start = st.sidebar.date_input("Start Date", end - timedelta(days=6))
if start > end:
    st.sidebar.error("Start date must be before End date")


start_str = start.strftime("%Y%m%d")
end_str = end.strftime("%Y%m%d")
df = fetch_nasa_data(start_str, end_str, lat=28.6, lon=77.2, parameter="T2M")
df["Date"] = pd.to_datetime(df["Date"], format="%Y%m%d")


df["MA_3"] = df["T2M"].rolling(window=3, min_periods=1).mean()


colors = pd.cut(df["T2M"], bins=5, labels=["#1f77b4","#2ca02c","#ff7f0e","#d62728","#9467bd"])
df["color"] = colors

frames = []
for i in range(len(df)):
    frames.append(go.Frame(
        data=[
            go.Scatter(
                x=df["Date"][:i+1],
                y=df["T2M"][:i+1],
                mode="lines+markers",
                line=dict(color="red", width=2),
                marker=dict(size=12, color=df["color"][:i+1]),
                name="Temperature"
            ),
            go.Scatter(
                x=df["Date"][:i+1],
                y=df["MA_3"][:i+1],
                mode="lines",
                line=dict(color="yellow", width=2, dash="dash"),
                name="3-day MA"
            )
        ],
        name=str(i)
    ))


fig = go.Figure(
    data=[
        go.Scatter(x=[], y=[], mode="lines+markers", marker=dict(size=12)),
        go.Scatter(x=[], y=[], mode="lines", line=dict(color="yellow", dash="dash"))
    ],
    layout=go.Layout(
        xaxis=dict(title="Date", showgrid=True, gridcolor="gray", color="white"),
        yaxis=dict(title="Temperature (°C)", showgrid=True, gridcolor="gray", color="white"),
        plot_bgcolor="black",
        paper_bgcolor="black",
        font=dict(color="white"),
        title="Daily Average Temperature",
        hovermode="x unified",
        updatemenus=[dict(type="buttons",
                          showactive=False,
                          buttons=[dict(label="Play",
                                        method="animate",
                                        args=[None, {"frame": {"duration":500, "redraw": True},
                                                     "fromcurrent": True, "transition": {"duration": 300}}])])]
    ),
    frames=frames
)

st.plotly_chart(fig, use_container_width=True)


if st.checkbox("Show Raw Data"):
    st.dataframe(df)