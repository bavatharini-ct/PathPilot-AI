
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing. Check your .env file.")

# Set a 30-second request timeout
client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(timeout=30000)
)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_ai_response(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        print(f"Gemini API error: {error}")
        raise RuntimeError(
            "Unable to generate an AI response. Please try again."
        ) from error
