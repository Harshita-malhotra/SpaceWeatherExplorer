from utils import fetch_nasa_data
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from datetime import date, timedelta

st.set_page_config(layout="wide")
st.title("Rainfall Trends ")

st.sidebar.header("Select Date Range")
end = st.sidebar.date_input("End Date", date.today())
start = st.sidebar.date_input("Start Date", end - timedelta(days=6))

if start > end:
    st.sidebar.error("Start date must be before End date")


start_str = start.strftime("%Y%m%d")
end_str = end.strftime("%Y%m%d")

df = fetch_nasa_data(start_str, end_str, lat=28.6, lon=77.2, parameter="PRECTOTCORR")
df["Date"] = pd.to_datetime(df["Date"], format="%Y%m%d")
df.rename(columns={"PRECTOTCORR": "Rainfall (mm)"}, inplace=True)

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df["Date"],
    y=df["Rainfall (mm)"],
    mode="lines+markers",
    line=dict(color="dodgerblue", width=3),
    marker=dict(size=10, color="aqua", line=dict(width=2, color="darkblue")),
    name="Rainfall"
))


frames = [
    go.Frame(
        data=[
            go.Scatter(
                x=df["Date"][:k+1],
                y=df["Rainfall (mm)"][:k+1],
                mode="lines+markers",
                line=dict(color="dodgerblue", width=3),
                marker=dict(size=10, color="aqua", line=dict(width=2, color="darkblue")),
            )
        ],
        name=str(k)
    )
    for k in range(len(df))
]

fig.frames = frames

fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Rainfall (mm)",
    hovermode="x unified",
    plot_bgcolor="white",   
    paper_bgcolor="white",
    font=dict(color="blue"),
    title="🌧 Daily Rainfall (Animated Line Reveal)",
    title_x=0.5,
    updatemenus=[{
        "type": "buttons",
        "buttons": [
            {"label": "▶ Animate", "method": "animate", "args": [None, {"frame": {"duration": 500, "redraw": True}, "fromcurrent": True}]},
            {"label": "⏸ Stop", "method": "animate", "args": [[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate"}]}
        ],
        "x": 0.1,
        "y": -0.2
    }]
)

st.plotly_chart(fig, use_container_width=True)

# --- Raw Data ---
if st.checkbox("Show Raw Data"):
    st.dataframe(df)