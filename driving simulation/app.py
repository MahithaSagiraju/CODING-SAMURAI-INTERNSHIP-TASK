import streamlit as st
import os

st.set_page_config(
    page_title="Autonomous Driving AI",
    page_icon="🚘",
    layout="wide"
)

# ---------- CSS ----------
st.markdown("""
<style>

.big-title{
    font-size:60px;
    font-weight:800;
    color:white;
}

.subtitle{
    font-size:20px;
    color:#9CA3AF;
}

.glow-card{
    background:#111827;
    border-radius:20px;
    padding:25px;
    border:1px solid #8B5CF6;
    box-shadow:0 0 20px rgba(139,92,246,0.3);
    text-align:center;
}

.metric-title{
    color:#A1A1AA;
    font-size:18px;
}

.metric-value{
    color:white;
    font-size:30px;
    font-weight:bold;
}

.hero-box{
    padding:40px;
    border-radius:25px;
    background:linear-gradient(135deg,#0B1120,#111827);
    border:1px solid rgba(139,92,246,0.5);
}

.section-box{
    background:#111827;
    padding:25px;
    border-radius:20px;
    border:1px solid rgba(139,92,246,0.3);
}

</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown(
    """
    <div class="hero-box">
        <div class="big-title">
            🚘 Autonomous Driving AI
        </div>
        <div class="subtitle">
            Train, test and evaluate reinforcement learning models
            for self-driving cars using PPO + Gymnasium.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

# ---------- STATUS ----------
model_exists = os.path.exists(
    "model/autonomous_driving_model.zip"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="glow-card">
            <div class="metric-title">
                AI Algorithm
            </div>
            <div class="metric-value">
                PPO
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="glow-card">
            <div class="metric-title">
                Environment
            </div>
            <div class="metric-value">
                CarRacing-v3
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:

    status = (
        "Trained ✅"
        if model_exists
        else "Not Trained ❌"
    )

    st.markdown(
        f"""
        <div class="glow-card">
            <div class="metric-title">
                Model Status
            </div>
            <div class="metric-value">
                {status}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")
st.write("")

# ---------- INFO ----------
left, right = st.columns(2)

with left:
    st.markdown("""
### ⚡ Features

- PPO Reinforcement Learning  
- Autonomous Driving Simulation  
- AI Training Dashboard  
- Model Testing  
- Performance Evaluation  
- Streamlit AI Web App
""")

with right:
    st.markdown("""
### 🧠 Tech Stack

- Python  
- Gymnasium  
- Stable-Baselines3  
- Streamlit  
- PPO Algorithm
""")

st.markdown("---")
st.caption("Built with Reinforcement Learning + Streamlit ⚡")