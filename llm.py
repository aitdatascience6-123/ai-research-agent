
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


def generate_answer(prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


def generate_image_answer(question, image_bytes, mime_type):

    if not question:
        question = "Describe this image in detail."

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type=mime_type
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=[
            question,
            image_part
        ]
    )

    return response.text
