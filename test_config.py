import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

if api_key:
    print("API key loaded successfully.")
else:
    print("API key is missing.")

if model:
    print(f"Configured model: {model}")
else:
    print("Model configuration is missing.")