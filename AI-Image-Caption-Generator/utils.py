import json
from PIL import Image
from gtts import gTTS
from deep_translator import GoogleTranslator


def load_image(uploaded_file):
    return Image.open(uploaded_file)


def save_history(image_name, captions):

    data = []

    try:
        with open(
            "history.json",
            "r"
        ) as file:
            data = json.load(file)

    except Exception:
        pass

    entry = {
        "image_name": image_name,
        "captions": captions
    }

    data.append(entry)

    with open(
        "history.json",
        "w"
    ) as file:
        json.dump(
            data,
            file,
            indent=4
        )


def load_history():

    try:
        with open(
            "history.json",
            "r"
        ) as file:

            return json.load(file)

    except Exception:
        return []


def clear_history():

    with open(
        "history.json",
        "w"
    ) as file:

        json.dump([], file)


def text_to_speech(text):

    tts = gTTS(
        text=text,
        lang="en"
    )

    audio_file = "caption.mp3"

    tts.save(audio_file)

    return audio_file


def translate_caption(
    text,
    target_language
):

    translated = (
        GoogleTranslator(
            source="auto",
            target=target_language
        ).translate(text)
    )

    return translated


def get_image_metadata(
    uploaded_file,
    image
):

    file_size = (
        uploaded_file.size
        / 1024
    )

    width, height = image.size

    metadata = {
        "Filename":
        uploaded_file.name,

        "File Type":
        uploaded_file.type,

        "Size (KB)":
        round(file_size, 2),

        "Resolution":
        f"{width} x {height}"
    }

    return metadata