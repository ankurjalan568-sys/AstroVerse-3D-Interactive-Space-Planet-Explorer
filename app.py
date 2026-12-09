import streamlit as st
import plotly.graph_objects as go
import numpy as np

# Page Configuration & Dark Space Theme
st.set_page_config(page_title="AstroVerse 3D Explorer", page_icon="🪐", layout="wide")

# Custom CSS for Space Gradient Background & Styling
st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle at top right, #1b2735 0%, #090a0f 100%);
        color: #ffffff;
    }
    .metric-card {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 15px;
        padding: 15px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🪐 AstroVerse 3D: Interactive Space & Planet Explorer")
st.write("अंतरिक्ष की सैर करें, 3D सोलर सिस्टम को घुमाकर देखें, और दूसरे ग्रहों पर अपना वज़न और यात्रा का समय जानें!")

# Planet Data
planets = {
    "Mercury (बुध)": {"dist": 0.39, "gravity": 0.38, "year_days": 88, "color": "#A5A5A5", "size": 8, "temp": "167°C", "info": "सूर्य के सबसे करीब और सबसे छोटा ग्रह।"},
    "Venus (शुक्र)": {"dist": 0.72, "gravity": 0.90, "year_days": 225, "color": "#E3BB76", "size": 12, "temp": "464°C", "info": "सौरमंडल का सबसे गर्म ग्रह, जो उल्टी दिशा में घूमता है।"},
    "Earth (पृथ्वी)": {"dist": 1.00, "gravity": 1.00, "year_days": 365, "color": "#2E86C1", "size": 13, "temp": "15°C", "info": "हमारा घर, जहाँ जीवन और पानी मौजूद है।"},
    "Mars (मंगल)": {"dist": 1.52, "gravity": 0.38, "year_days": 687, "color": "#E74C3C", "size": 10, "temp": "-65°C", "info": "लाल ग्रह, जहाँ सौरमंडल का सबसे ऊँचा पर्वत Olympus Mons है।"},
    "Jupiter (बृहस्पति)": {"dist": 2.50, "gravity": 2.34, "year_days": 4333, "color": "#D35400", "size": 24, "temp": "-110°C", "info": "सबसे बड़ा ग्रह, जिसमें 1,300 पृथ्वियाँ समा सकती हैं।"},
    "Saturn (शनि)": {"dist": 3.40, "gravity": 1.06, "year_days": 10759, "color": "#F4D03F", "size": 20, "temp": "-140°C", "info": "खूबसूरत बर्फीले छल्लों (Rings) वाला अनोखा ग्रह।"}
}

# Sidebar Controls
st.sidebar.header("🚀 अपना स्पेस मिशन सेट करें")
selected_planet = st.sidebar.selectbox("कौन से ग्रह पर जाना है?", list(planets.keys()), index=3)
user_weight = st.sidebar.slider("पृथ्वी पर आपका वज़न (kg)", 30, 120, 60)
user_age = st.sidebar.slider("पृथ्वी पर आपकी उम्र (साल)", 10, 80, 20)
rocket_speed = st.sidebar.slider("रॉकेट की स्पीड (हज़ार km/h)", 20, 200, 50)

p_data = planets[selected_planet]

# Calculations
new_weight = round(user_weight * p_data["gravity"], 1)
new_age = round((user_age * 365) / p_data["year_days"], 2)
distance_km = abs(p_data["dist"] - 1.0) * 149600000  # Distance from Earth in km
travel_days = int(distance_km / (rocket_speed * 1000 * 24)) if selected_planet != "Earth (पृथ्वी)" else 0

# Live Dashboard Cards
st.subheader(f"📡 लाइव मिशन रिपोर्ट: {selected_planet}")
c1, c2, c3, c4 = st.columns(4)
c1.metric("इस ग्रह पर आपका वज़न", f"{new_weight} kg", f"{round(new_weight - user_weight, 1)} kg अंतर")
c2.metric("इस ग्रह पर आपकी उम्र", f"{new_age} साल", f"1 साल = {p_data['year_days']} दिन")
c3.metric("रॉकेट से यात्रा का समय", f"{travel_days:,} दिन", f"{rocket_speed}k km/h स्पीड")
c4.metric("औसत तापमान", p_data["temp"])

st.info(f"💡 **खास बात:** {p_data['info']}")

# Interactive 3D Solar System Model
st.subheader("🌌 इंटरैक्टिव 3D सोलर सिस्टम (माउस से घुमाकर और ज़ूम करके देखें)")

fig = go.Figure()

# Add Sun at Center
fig.add_trace(go.Scatter3d(
    x=[0], y=[0], z=[0],
    mode='markers+text',
    marker=dict(size=30, color='#FFD700', opacity=1),
    text=["☀️ Sun"],
    textposition="top center",
    name="Sun"
))

# Add Orbits and Planets
theta = np.linspace(0, 2 * np.pi, 100)
for name, data in planets.items():
    r = data["dist"]
    # Orbit ring
    fig.add_trace(go.Scatter3d(
        x=r * np.cos(theta),
        y=r * np.sin(theta),
        z=np.zeros_like(theta),
        mode='lines',
        line=dict(color='rgba(255,255,255,0.2)', width=2),
        showlegend=False
    ))
    
    # Planet position (highlight selected planet)
    angle = hash(name) % 360
    px, py = r * np.cos(np.radians(angle)), r * np.sin(np.radians(angle))
    is_selected = (name == selected_planet)
    
    fig.add_trace(go.Scatter3d(
        x=[px], y=[py], z=[0],
        mode='markers+text',
        marker=dict(
            size=data["size"] + (6 if is_selected else 0),
            color=data["color"],
            line=dict(color='white', width=3 if is_selected else 0)
        ),
        text=[f"📍 {name}" if is_selected else name.split()[0]],
        textposition="top center",
        name=name
    ))

fig.update_layout(
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        bgcolor='rgba(0,0,0,0)'
    ),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    margin=dict(l=0, r=0, b=0, t=0),
    height=550,
    font=dict(color="white")
)

st.plotly_chart(fig, use_container_width=True)
