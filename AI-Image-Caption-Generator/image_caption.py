from transformers import VisionEncoderDecoderModel
from transformers import ViTImageProcessor
from transformers import AutoTokenizer
from PIL import Image
import torch


class ImageCaptionGenerator:

    def __init__(self):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available()
            else "cpu"
        )

        self.model_name = (
            "nlpconnect/vit-gpt2-image-captioning"
        )

        self.model = (
            VisionEncoderDecoderModel
            .from_pretrained(self.model_name)
        )

        self.feature_extractor = (
            ViTImageProcessor
            .from_pretrained(self.model_name)
        )

        self.tokenizer = (
            AutoTokenizer
            .from_pretrained(self.model_name)
        )

        self.model.to(self.device)

    def generate_captions(
        self,
        image,
        num_captions=5,
        max_length=40
    ):

        if image.mode != "RGB":
            image = image.convert("RGB")

        pixel_values = self.feature_extractor(
            images=image,
            return_tensors="pt"
        ).pixel_values

        pixel_values = pixel_values.to(self.device)

        output_ids = self.model.generate(
            pixel_values,
            max_length=max_length,
            num_beams=num_captions,
            num_return_sequences=num_captions,
            early_stopping=True
        )

        captions = []

        for output in output_ids:

            caption = self.tokenizer.decode(
                output,
                skip_special_tokens=True
            )

            captions.append(
                caption.capitalize()
            )

        return captions