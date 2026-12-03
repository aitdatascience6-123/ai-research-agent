
from dotenv import load_dotenv
from google import genai
import os

# API key load karna
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Gemini AI connect karna
client = genai.Client(api_key=api_key)


def generate_answer(prompt):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
