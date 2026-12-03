import os

from dotenv import load_dotenv
from google import genai

from src.schemas import FeedbackClassification

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("GEMINI_API_KEY")

api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", bool(api_key))
print("API key length:", len(api_key) if api_key else 0)

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

# Initialize the AI client
client = genai.Client(api_key=api_key,
                      http_options={
        "timeout": 30000
    })

def ask_llm(prompt):

    print("Sending request to Gemini...")

    response = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=prompt,
    response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": FeedbackClassification.model_json_schema()
        }
    )

    print("Response received from Gemini!")

    return response.output_text