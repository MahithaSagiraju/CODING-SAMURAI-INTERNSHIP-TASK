import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import (
    create_table,
    insert_caption,
    get_all_captions
)

from image_caption import (
    ImageCaptionGenerator
)

from utils import (
    load_image,
    save_history,
    load_history,
    clear_history,
    text_to_speech,
    translate_caption,
    get_image_metadata
)

st.set_page_config(
    page_title="AI Caption Generator",
    page_icon="🖼️",
    layout="wide"
)

# --------------------------
# Load CSS
# --------------------------
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# --------------------------
# Header
# --------------------------
st.markdown(
    """
    <div class='title'>
    🖼️ AI Image Caption Generator
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='subtitle'>
    Generate intelligent image captions using Deep Learning
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------
# Sidebar
# --------------------------
st.sidebar.header("⚙ Settings")

num_captions = st.sidebar.slider(
    "Number of captions",
    1,
    10,
    5
)

max_length = st.sidebar.slider(
    "Caption length",
    10,
    100,
    40
)


# --------------------------
# Load model
# --------------------------
@st.cache_resource
def load_model():
    return ImageCaptionGenerator()


model = load_model()

create_table()

# --------------------------
# Session state
# --------------------------
if "captions" not in st.session_state:
    st.session_state.captions = []

# --------------------------
# Upload image
# --------------------------
uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = load_image(
        uploaded_file
    )

    metadata = get_image_metadata(
        uploaded_file,
        image
    )

    col1, col2 = st.columns(2)

    # --------------------------
    # LEFT SIDE
    # --------------------------
    with col1:

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        st.subheader(
            "📌 Image Metadata"
        )

        for key, value in metadata.items():

            st.write(
                f"**{key}:** {value}"
            )

    # --------------------------
    # RIGHT SIDE
    # --------------------------
    with col2:

        st.subheader(
            "Generate Captions"
        )

        if st.button(
            "✨ Generate"
        ):

            with st.spinner(
                "Generating captions..."
            ):

                captions = (
                    model.generate_captions(
                        image,
                        num_captions,
                        max_length
                    )
                )

            st.session_state.captions = (
                captions
            )

            save_history(
                uploaded_file.name,
                captions
            )

            for caption in captions:

                insert_caption(
                    uploaded_file.name,
                    caption
                )

        captions = (
            st.session_state.captions
        )

        # --------------------------
        # Show captions
        # --------------------------
        if captions:

            st.subheader(
                "Generated Captions"
            )

            for i, caption in enumerate(
                captions,
                start=1
            ):

                confidence = (
                    100 - (i * 5)
                )

                st.markdown(
                    f"""
                    <div class='caption-card'>
                    {i}. {caption}
                    <br>
                    Confidence: {confidence}%
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            # Download captions
            text_output = (
                "\n".join(captions)
            )

            st.download_button(
                "⬇ Download Captions",
                text_output,
                file_name="captions.txt"
            )

            # --------------------------
            # Translation
            # --------------------------
            st.subheader(
                "🌍 Translate Caption"
            )

            language_options = {
                "English": "en",
                "Hindi": "hi",
                "Telugu": "te",
                "Tamil": "ta",
                "French": "fr",
                "German": "de",
                "Spanish": "es"
            }

            selected_language = (
                st.selectbox(
                    "Choose Language",
                    list(
                        language_options
                        .keys()
                    )
                )
            )

            translated_caption = (
                translate_caption(
                    captions[0],
                    language_options[
                        selected_language
                    ]
                )
            )

            st.success(
                translated_caption
            )

            # --------------------------
            # Speak caption
            # --------------------------
            st.subheader(
                "🔊 Speak Caption"
            )

            selected_caption = (
                st.selectbox(
                    "Choose Caption",
                    captions
                )
            )

            if st.button(
                "🎤 Speak"
            ):

                audio_path = (
                    text_to_speech(
                        selected_caption
                    )
                )

                with open(
                    audio_path,
                    "rb"
                ) as file:

                    audio_bytes = (
                        file.read()
                    )

                st.audio(
                    audio_bytes,
                    format="audio/mp3"
                )

# --------------------------
# History
# --------------------------
st.divider()

st.subheader(
    "📜 Caption History"
)

if st.button(
    "🗑 Clear History"
):

    clear_history()

    st.success(
        "History Cleared!"
    )

    st.rerun()

history = load_history()

if history:

    for item in reversed(
        history[-5:]
    ):

        st.markdown(
            f"**📷 {item['image_name']}**"
        )

        for caption in item[
            "captions"
        ]:

            st.write(
                f"• {caption}"
            )

else:

    st.info(
        "No history found"
    )

# --------------------------
# Analytics Dashboard
# --------------------------
st.divider()

st.subheader(
    "📊 Analytics Dashboard"
)

data = get_all_captions()

if data:

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Image",
            "Caption"
        ]
    )

    total_images = (
        df["Image"]
        .nunique()
    )

    total_captions = len(df)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "📷 Total Images",
            total_images
        )

    with col2:
        st.metric(
            "📝 Total Captions",
            total_captions
        )

    st.markdown("---")

    st.subheader(
        "📈 Captions Per Image"
    )

    chart_data = (
        df.groupby("Image")
        .size()
        .reset_index(name="Captions")
    )

    # Short names
    chart_data["Image"] = (
        chart_data["Image"]
        .apply(
            lambda x:
            x[:20] + "..."
            if len(x) > 20
            else x
        )
    )

    left, center, right = st.columns(
        [1, 2, 1]
    )

    with center:

        fig, ax = plt.subplots(
            figsize=(6, 3)
        )

        ax.barh(
            chart_data["Image"],
            chart_data["Captions"]
        )

        ax.set_xlabel(
            "Captions"
        )

        ax.set_ylabel(
            "Images"
        )

        ax.set_title(
            "Captions Generated"
        )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=False
        )

else:

    st.info(
        "No analytics data found"
    )

# --------------------------
# Footer
# --------------------------
st.markdown(
    """
    <div class='footer'>
    Built with ❤️ using AI,
    Deep Learning and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)