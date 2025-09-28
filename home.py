
import streamlit as st
import pandas as pd
from datetime import date, timedelta
from utils import sample_fallback
import base64
import os

st.set_page_config(page_title="Space Weather Explorer", layout="wide")

st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)



def get_image_path(filename):
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return os.path.join(dir_path, filename)

image_path = get_image_path("i1.jpg")
with open(image_path, "rb") as f:
    img_data = f.read()
img_base64 = base64.b64encode(img_data).decode()

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{img_base64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<style>

.navbar-container {
    width: 100%;
    display: flex;
    justify-content: center;
    position: fixed;
    top: 0;
    left: 0;
    z-index: 999;
    background-color: rgba(0,0,0,0.6);
    padding: 12px 0;
}
.navbar-button {
    color: yellow !important;
    background-color: transparent;
    border: none;
    margin: 0 20px;
    font-size: 20px;
    font-weight: bold;
    cursor: pointer;
    text-decoration: none !important;
    transition: color 0.3s, transform 0.3s;
}
.navbar-button:hover {
    color: #ACD7EC !important;
    
}


.metric-box {
    background: rgba(0,0,0,0.5);
    border-radius: 15px;
    padding: 20px;
    color: #ffffff;
    text-align: center;
    font-size: 20px;
    font-weight: bold;
    transition: transform 0.3s, background 0.3s, box-shadow 0.3s;
}
.metric-box:hover {
    background: rgba(255,255,255,0.2);
    box-shadow: 0 8px 20px rgba(0,0,0,0.5);
}

.title-text {
    color: #FFD700;
    font-size: 38px;
    font-weight: bold;
    text-align: center;
    text-shadow: 2px 2px #000000;
    margin-bottom: 20px;
    margin-top: 120px; 
}

.info-text, .stMarkdown p {
    color: #E0E0E0;
    font-size: 30px;
    line-height: 1.6;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.7);
    transition: color 0.3s, transform 0.3s;
    text-align:center;
}
.info-text:hover, .stMarkdown p:hover {
    color: #FFD700;
    transform: scale(1.02);
}
</style>
""", unsafe_allow_html=True)

st.markdown(f'''
<div class="navbar-container">
    <a class="navbar-button" href="/Story_and_Community">Story & Community</a>
    <a class="navbar-button" href="/Temperature">Temperature</a>
    <a class="navbar-button" href="/Rainfall">Rainfall</a>
    <a class="navbar-button" href="/Solar_Radiation">Solar Radiation</a>
    <a class="navbar-button" href="/Data_and_Download">Data & Download</a>
</div>
''', unsafe_allow_html=True)

def home_page():
    with open("logo1.jpeg", "rb") as f:  # replace with your logo path
        banner_b64 = base64.b64encode(f.read()).decode()
    
    st.markdown(
        f"""
        <div style="display: flex; justify-content: center; margin-top: 30px;;">
            <img src="data:image/jpeg;base64,{banner_b64}" alt="Logo" 
                 style="width:120px; height:120px; object-fit:cover; border-radius:50%; box-shadow:0 0 20px #FFD700;">
        </div>
        <h1 class="title-text"> Space Weather Explorer — NASA Stellar Stories</h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="info-text">Welcome! Explore solar activity, temperature, rainfall, solar radiation, and full data.</div>', unsafe_allow_html=True)

    end = date.today()
    start = end - timedelta(days=6)
    df = sample_fallback(start, end)  # fallback data
    latest = df.iloc[-1]
    cols = st.columns(3)
    cols[0].markdown(f'<div class="metric-box"> Temperature<br>{latest["Temperature (°C)"]} °C</div>', unsafe_allow_html=True)
    cols[1].markdown(f'<div class="metric-box"> Rainfall<br>{latest["Precipitation (mm)"]} mm</div>', unsafe_allow_html=True)
    cols[2].markdown(f'<div class="metric-box"> Solar Radiation<br>{latest["Solar Radiation (MJ/m²)"]}</div>', unsafe_allow_html=True)

home_page()

st.markdown('<div class="info-text">Use the navbar above to explore different features.</div>', unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; margin-top:50px; font-size:16px; color:#E0E0E0;">
    Made with ❤️ by <strong>Astroverse</strong> | 
    Data Source: <a href="https://power.larc.nasa.gov/" target="_blank" style="color:#FFD700; text-decoration:none;">NASA POWER</a> | 
    Explore the universe of solar activity and weather trends.
</div>
""", unsafe_allow_html=True)
