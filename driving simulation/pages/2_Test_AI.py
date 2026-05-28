import streamlit as st
import subprocess
import os
import sys

st.set_page_config(
    page_title="Test AI",
    page_icon="🚗",
    layout="wide"
)

# ---------- CSS ----------
st.markdown("""
<style>

.metric-card{
    background:#111827;
    padding:20px;
    border-radius:20px;
    border:1px solid rgba(139,92,246,0.3);
    box-shadow:0 0 20px rgba(139,92,246,0.2);
    text-align:center;
}

.metric-title{
    color:#A1A1AA;
    font-size:16px;
}

.metric-value{
    color:white;
    font-size:28px;
    font-weight:bold;
}

.test-box{
    background:#111827;
    padding:30px;
    border-radius:25px;
    border:1px solid rgba(139,92,246,0.3);
    box-shadow:0 0 20px rgba(139,92,246,0.2);
}

</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("🚗 Autonomous Driving Simulation")

st.markdown("""
Test the trained **Autonomous Driving AI Model**
inside the **CarRacing-v3 environment**.
""")

st.write("")

# ---------- MODEL STATUS ----------
MODEL_PATH = "model/autonomous_driving_model.zip"

model_exists = os.path.exists(MODEL_PATH)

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
        "Detected ✅"
        if model_exists
        else "Missing ❌"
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

# ---------- TEST PANEL ----------
st.markdown(
    '<div class="test-box">',
    unsafe_allow_html=True
)

st.subheader("⚡ Test Autonomous Driving")

if model_exists:
    st.success("Model detected successfully.")
else:
    st.error("No trained model found.")

st.info(
    "Click the button below to launch autonomous driving simulation."
)

if st.button("🚀 Start Autonomous Driving"):

    if not model_exists:
        st.error(
            "Please train the model first."
        )

    else:

        with st.spinner(
            "Running autonomous driving simulation..."
        ):

            process = subprocess.run(
                [
                    sys.executable,
                    "test.py"
                ],
                capture_output=True,
                text=True
            )

            if process.returncode == 0:

                st.success(
                    "✅ Simulation completed!"
                )

                st.balloons()

                st.code(
                    process.stdout
                )

            else:

                st.error(
                    "❌ Simulation failed"
                )

                st.code(
                    process.stderr
                )

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

st.write(
    "The AI agent drives automatically using the trained PPO model."
)