import streamlit as st
import subprocess
import os
import sys
import time

st.set_page_config(
    page_title="Train AI",
    page_icon="🧠",
    layout="wide"
)

# ---------- CSS ----------
st.markdown("""
<style>

.train-card{
    background:#111827;
    padding:30px;
    border-radius:25px;
    border:1px solid rgba(139,92,246,0.4);
    box-shadow:0 0 20px rgba(139,92,246,0.2);
}

.metric-card{
    background:#111827;
    padding:20px;
    border-radius:20px;
    border:1px solid rgba(139,92,246,0.3);
    text-align:center;
}

.metric-title{
    color:#A1A1AA;
    font-size:16px;
}

.metric-value{
    font-size:28px;
    color:white;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("🧠 Train Autonomous Driving AI")

st.markdown("""
Train a reinforcement learning model using **PPO Algorithm**
inside **CarRacing-v3 Environment**.
""")

st.write("")

# ---------- STATUS ----------
model_exists = os.path.exists(
    "model/autonomous_driving_model.zip"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">
            Algorithm
        </div>
        <div class="metric-value">
            PPO
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">
            Environment
        </div>
        <div class="metric-value">
            CarRacing-v3
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:

    status = (
        "Ready ✅"
        if model_exists
        else "Not Trained ❌"
    )

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">
            Model Status
        </div>
        <div class="metric-value">
            {status}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ---------- TRAINING PANEL ----------
st.markdown(
    '<div class="train-card">',
    unsafe_allow_html=True
)

st.subheader("⚡ Training Configuration")

timesteps = st.slider(
    "Training Timesteps",
    min_value=1000,
    max_value=100000,
    value=10000,
    step=1000
)

st.info(
    f"Selected Timesteps: {timesteps}"
)

if st.button("🚀 Start Training"):

    st.info("Training started...")

    progress = st.progress(0)
    status_text = st.empty()

    try:

        process = subprocess.Popen(
            [
                sys.executable,
                "train.py",
                str(timesteps)
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        for i in range(100):
            progress.progress(i + 1)
            status_text.text(
                f"Training AI... {i+1}%"
            )
            time.sleep(0.15)

        stdout, stderr = process.communicate()

        if process.returncode == 0:
            st.success(
                "✅ Model trained successfully!"
            )

            st.balloons()

        else:
            st.error(
                "❌ Training failed"
            )
            st.code(stderr)

    except Exception as e:
        st.error(f"Error: {e}")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

st.write(
    "Recommended: 10,000+ timesteps for better driving."
)