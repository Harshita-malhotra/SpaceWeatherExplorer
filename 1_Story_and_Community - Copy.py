import streamlit as st
from datetime import date, timedelta
import base64
import os
from utils import sample_fallback, fetch_power

st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.golden-box {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 25px;
    color: #fff;
    box-shadow: 0 0 25px 5px rgba(255,215,0,0.6);
    margin: 20px auto;
    max-width: 900px;
    border: 2px solid #ffd700;
}

.profile-box {
    text-align: center;
    font-size: 16px;
}

.avatar-img {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    margin-bottom: 10px;
    border: 3px solid #ffd700;
}

.avatar {
    font-size: 60px;
    text-align: center;
}

.story-box {
    font-size: 18px;
    line-height: 1.6;
}

.frame-title {
    text-align: center;
    font-size: 24px;
    color: #ffd700;
    margin-top: 20px;
    text-shadow: 2px 2px 6px rgba(0,0,0,0.5);
}

.animation-img {
    width: 100%;
    max-width: 500px;
    display: block;
    margin: 15px auto;
    border-radius: 15px;
    border: 2px solid #ffd700;
}

.stApp {
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
</style>
""", unsafe_allow_html=True)

def get_image_path(filename):
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return os.path.join(dir_path, filename)

def load_animation(filename):
    try:
        path = get_image_path(filename)
        with open(path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except FileNotFoundError:
        return None

try:
    image_path = get_image_path("i2.jpg")
    with open(image_path, "rb") as f:
        img_data = f.read()
    img_base64 = base64.b64encode(img_data).decode()
    st.markdown(f'<style>.stApp {{background-image: url("data:image/jpg;base64,{img_base64}");}}</style>', unsafe_allow_html=True)
except FileNotFoundError:
    st.markdown("<style>.stApp { background-color: #000428; }</style>", unsafe_allow_html=True)

st.markdown("<h1>🌞 Stellar Stories & Community Impact</h1>", unsafe_allow_html=True)

end = date.today()
start = end - timedelta(days=6)
try:
    df = fetch_power(start, end)
except:
    df = sample_fallback(start, end)
latest = df.iloc[-1]

st.markdown('<p class="dropdown-label">Select Space Weather Activity:</p>', unsafe_allow_html=True)
activity = st.selectbox("", ["Select your choice", "Solar Flare", "CME", "Solar Wind", "Geomagnetic Storm"])
st.markdown('<p class="dropdown-label">Select Community:</p>', unsafe_allow_html=True)
community = st.selectbox("", ["Select your choice", "Farmer", "Pilot", "Astronaut", "Power Grid Engineer"])

default_poem = """
<div class="golden-box">
    <p><b>SolarSutra</b>, the story we tell,</p>
    <p>Of how the sun shines and makes us well!</p>
    <p>With NASA's power, we stand strong and true,</p>
    <p>Space weather's mystery, solved for me and you!</p>
</div>
"""

community_profiles = {
    "Farmer": {"avatar_filename":"farmer.jpeg","name": "Rajesh","age": "45","occupation": "Organic Crop Farmer","region": "Maharashtra"},
    "Pilot": {"avatar_filename": "pilot.jpeg","name": "Elena","age": "34","occupation": "Commercial Airline Pilot","region": "Europe Routes"},
    "Astronaut": {"avatar_filename": "astro.jpeg","name": "Marcus","age": "38","occupation": "ISS Mission Specialist","region": "International Space Station"},
    "Power Grid Engineer": {"avatar_filename": "grid.jpeg","name": "Daniel","age": "42","occupation": "Electrical Grid Operator","region": "Canada"}
}

story_map = {
    ("Solar Flare", "Farmer"): {
        0: """High above, on the fiery Sun, a cheeky flare named Sunny stretched out like a giant glowing dragon.
            “I’m bored! Time to visit Earth!” he shouted, zooming off with sparks trailing behind.
            “Sunny, behave yourself!” called the Sun, but Sunny just laughed, “Adventure awaits!”""",
        1: """Orbiting Earth, Professor Satellite blinked in alarm.
“Oh no, Sunny’s on the way!” he beeped.
On Earth, Rajesh, a 58-year-old farmer from Maharashtra, checked his phone for weather updates.
But the screen flickered, showed random numbers, and then froze.
“Huh? My weather app is acting like my old TV!” Rajesh frowned.""",
        2: """Impact on the Community (Rajesh Faces the Chaos)

The trouble began quickly:

Rajesh’s irrigation pump stopped mid-way. “Arre baap re! My sugarcane will think it’s fasting day!” he groaned.

His tractor’s GPS shouted nonsense: “Drive straight into the well!” Rajesh pulled the brakes just in time.

The mobile network vanished, so Rajesh couldn’t call the market to check crop prices.
Meanwhile, the cows mooed angrily because the electric milking machine had gone quiet.
Rajesh laughed, “Even the cows want a holiday today!”""",
        3:"""Conclusion & Lessons (Rajesh Reflects)

That night, Rajesh stood in his field, staring at the dancing green auroras Sunny had left behind.
“Hmm… you caused chaos, Sunny,” he chuckled, “but you also painted the sky so beautifully.”
Professor Satellite’s voice echoed,
“Remember, Rajesh—space weather is just like Earth weather. If we prepare, we can protect our tools, crops, and lives.”
Rajesh nodded wisely, “From now on, I’ll check space weather along with the monsoon forecast!”
And he told his fellow farmers:
🌟 Backup power is important.
🌟 GPS can get confused, so trust your eyes too.
🌟 And when the sky glows, just enjoy the free light show!"""
    },
    ("Solar Flare", "Pilot"): {0: "A solar flare bursts, sending charged particles toward Earth.",1: "Navigation satellites detect interference in signals.",2: "Pilots experience GPS instability during flight.",3: "Aviation systems adopt solar weather forecasting for safety."},
    ("Solar Flare", "Astronaut"): {0: "A strong solar flare sends a wave of radiation toward space stations.",1: "ISS instruments detect a surge in cosmic rays.",2: "Astronauts activate shielding and move to safe modules.",3: "Space crews stay alert with NASA’s real-time solar monitoring."},
    ("Solar Flare", "Power Grid Engineer"): {0: "A powerful solar flare disturbs Earth's magnetic field.",1: "Power grid sensors record voltage fluctuations.",2: "Engineers adjust transformers to prevent blackouts.",3: "Grid teams use space weather data for protection."},
    ("CME", "Farmer"): {0: "A CME releases a massive plasma cloud toward Earth.",1: "Magnetic field data shows strong disturbances.",2: "Weather shifts lead to irrigation schedule changes.",3: "Farmers adapt plans based on space weather forecasts."},
    ("CME", "Pilot"): {0: """CME Activity Begins (The Blast from the Sun)

On the Sun’s surface, a giant fiery bubble called Captain CME puffed up like a balloon.
“Time for a grand trip to Earth!” he boomed, tossing billions of charged particles into space.
The Sun sighed, “Be gentle, Captain!”
But Captain CME laughed, “Oh, I’ll just shake things up a little!” and raced toward Earth.""",
1: """Data from the Earth (Signals Detected)

Orbiting satellites felt the first hit.
“Uh-oh! Magnetic storm incoming!” beeped Professor Satellite.
Down on Earth, meteorologists warned: “Radio and GPS may be affected, especially near the poles!”
Far above the icy Arctic sky, Pilot Elena (34) checked her cockpit radio.
“Strange… why does the radio sound like popcorn?” she muttered as static filled her headset.""",
2: """Impact on the Community (Elena Faces Trouble)

The mischief began:

Elena’s radio messages from Air Traffic Control turned into gibberish: “Kzzzt—hello—kzzz—turn—aurora—kzzz!”

Her GPS blinked, showing the plane flying in circles over the ocean.

The compass needle spun like a dancer, refusing to point north.
Outside the window, green and purple auroras shimmered—beautiful, but a reminder of Captain CME’s storm.
Elena kept calm, switched to backup instruments, and joked,
“Captain CME, stop turning my plane into a merry-go-round!”""",
3: """Conclusion & Lessons (What We Learn)

After a few hours, Captain CME calmed down and drifted back toward space, leaving behind glowing skies.
Elena finally reconnected with Air Traffic Control and landed safely.
Looking at the auroras, she smiled,
“Well, Captain CME, you made flying tricky… but you also gave me the best window view ever.”

Professor Satellite explained:
“Space weather can disrupt pilots, astronauts, and even people on Earth.
🌟 Pilots need backup navigation tools.
🌟 Airlines plan routes carefully during space storms.
🌟 And remember—when the sky glows, it’s not just pretty lights, it’s space weather at work!”"""},
    ("CME", "Astronaut"): {0: "CME causes a radiation storm across space.",1: "ISS sensors warn of high radiation exposure.",2: "Astronauts take shelter in shielded compartments.",3: "Space missions prepare with radiation-safe modules."},
    ("CME", "Power Grid Engineer"): {0: "CME triggers a geomagnetic storm over Earth.",1: "Induced currents surge in power lines.",2: "Engineer stabilizes the grid to prevent damage.",3: "Resilient systems help prevent major outages."},
    ("Solar Wind", "Farmer"): {0: "Solar wind speeds rise, altering upper atmosphere.",1: "Temperature and UV radiation fluctuate slightly.",2: "Crop patterns show minor changes in growth.",3: "Farmers learn importance of solar cycles in agriculture."},
    ("Solar Wind", "Pilot"): {0: "Solar wind intensifies, affecting satellite communication.",1: "Navigation delays observed during flights.",2: "Pilots coordinate with control towers using backup systems.",3: "Solar alerts ensure smoother long-distance flights."},
    ("Solar Wind", "Astronaut"): {0: "Fast solar wind reaches the ISS orbit.",1: "Radiation monitors alert increased exposure.",2: "Astronauts schedule shifts to reduce time outside shielded areas.",3: "Continuous monitoring ensures crew safety."},
    ("Solar Wind", "Power Grid Engineer"): {0: "Solar wind causes small magnetic field fluctuations.",1: "Grid instruments record subtle current changes.",2: "Engineer adjusts system thresholds as precaution.",3: "Active monitoring prevents future risks."},
    ("Geomagnetic Storm", "Farmer"): {0: "A geomagnetic storm disrupts Earth's field.",1: "Weather data becomes unstable temporarily.",2: "GPS-based irrigation faces errors.",3: "Farmers prepare backups for tech-based systems."},
    ("Geomagnetic Storm", "Pilot"): {0: "Geomagnetic storm detected over polar regions.",1: "Navigation and comms interruptions occur.",2: "Flights rerouted to safer latitudes.",3: "Space weather data aids flight safety."},
    ("Geomagnetic Storm", "Astronaut"): {0: "Strong geomagnetic storm impacts space station orbit.",1: "ISS shields activate automatically.",2: "Astronauts move into radiation-safe zone.",3: "Training ensures readiness for such space events."},
    ("Geomagnetic Storm", "Power Grid Engineer"): {0: "Geomagnetic storm induces currents in power lines.",1: "Sensors record spikes in transformer activity.",2: "Engineer reroutes loads to balance grid.",3: "Preventive steps keep power stable."},
}

if activity != "Select your choice" and community != "Select your choice":
    date_str = latest['Date'].date()
    solar_rad = latest['Solar Radiation (MJ/m²)']
    temp = latest['Temperature (°C)']
    rain = latest['Precipitation (mm)']

    with st.expander(f"👤 Meet {community}", expanded=True):
        profile = community_profiles.get(community, {})
        avatar_file = profile.get('avatar_filename')
        avatar_html = '<div class="avatar">👤</div>'
        if avatar_file:
            avatar_base64 = load_animation(avatar_file)
            if avatar_base64:
                avatar_html = f'<img src="data:image/jpeg;base64,{avatar_base64}" class="avatar-img">'
        st.markdown(f"""
        <div class="golden-box profile-box">
            {avatar_html}
            <p><strong>Name:</strong> {profile.get('name')}</p>
            <p><strong>Occupation:</strong> {profile.get('occupation')}</p>
            <p><strong>Region:</strong> {profile.get('region')}</p>
        </div>
        """, unsafe_allow_html=True)

    if 'story_step' not in st.session_state:
        st.session_state.story_step = 0

    frames = {0: "Frame 1", 1: "Frame 2", 2: "Frame 3", 3: "Frame 4"}
    key = (activity, community)
    story_lines = story_map.get(key, {})

    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅ Prev") and st.session_state.story_step > 0:
            st.session_state.story_step -= 1
            st.rerun()
    with col2:
        story_step = st.slider("Jump to Frame", 0, 3, st.session_state.story_step)
        if story_step != st.session_state.story_step:
            st.session_state.story_step = story_step
            st.rerun()
    with col3:
        if st.button("Next ➡") and st.session_state.story_step < 3:
            st.session_state.story_step += 1
            st.rerun()

    current_step = st.session_state.story_step
    caption = story_lines.get(current_step, f"Story for {frames[current_step]} coming soon...")
    gif_name = f"{community.lower().replace(' ', '')}_{activity.lower().replace(' ', '_')}_frame{current_step}.gif"
    gif_base64 = load_animation(gif_name)

    st.markdown(f"<h2 class='frame-title'>{frames[current_step]}: {activity}</h2>", unsafe_allow_html=True)
    st.markdown(f'<div class="golden-box story-box"><p>{caption}</p></div>', unsafe_allow_html=True)

    if gif_base64:
        st.markdown(f'<img src="data:image/gif;base64,{gif_base64}" class="animation-img">', unsafe_allow_html=True)

else:
    st.markdown(default_poem, unsafe_allow_html=True)
