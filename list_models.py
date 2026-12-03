from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Models available to your API key:\n")

for model in client.models.list():
    methods = getattr(model, "supported_actions", [])
    if "generateContent" in methods:
        print(model.name)
