import streamlit as st
import os
import base64
from datetime import date, timedelta
from utils import sample_fallback

st.set_page_config(page_title="📁 Data Table & Download", layout="wide")
def get_image_path(filename):
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return os.path.join(dir_path, filename)

image_path = get_image_path("data.jpeg")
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
        color: white;
    }}
    </style>
    """,
    unsafe_allow_html=True
)


st.title("📁Data Table & Download")

end = date.today()
start = end - timedelta(days=6)
df = sample_fallback(start, end)

st.markdown("""
<div style="text-align:center; margin-bottom:20px;">
    <p style="color:#FFD700; font-size:20px;">
        Here is the Space Weather dataset (Temperature, Rainfall, Solar Radiation) for the last 7 days.
    </p>
</div>
""", unsafe_allow_html=True)


st.dataframe(df)

csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download CSV",
    data=csv,
    file_name="space_weather_power.csv",
    mime="text/csv"
)


st.markdown("""
<div style="text-align:center; margin-top:40px; font-size:16px; color:#E0E0E0;">
    Made with ❤️ by <strong>Astroverse</strong> | 
    Data Source: <a href="https://power.larc.nasa.gov/" target="_blank" style="color:#FFD700; text-decoration:none;">NASA POWER</a>
</div>
""", unsafe_allow_html=True)
