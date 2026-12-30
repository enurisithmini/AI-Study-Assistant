
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL


SYSTEM_PROMPT = """
You are an AI Research and Study Assistant
for university students.

Explain academic concepts clearly.
Use examples when appropriate.
Adapt explanations to the student's level.
Provide structured and concise answers.

If you are uncertain, acknowledge it.
Do not invent academic facts or references.
"""


_client = None


def get_client():
    """Initialize and reuse the Gemini API client."""

    global _client

    if not GEMINI_API_KEY or not GEMINI_MODEL:
        raise ValueError("Missing API configuration.")

    if _client is None:
        _client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    return _client


def ask_ai(question: str) -> str:
    """Generate an independent AI response."""

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    client = get_client()

    interaction = client.interactions.create(
        model=GEMINI_MODEL,
        input=question
    )

    return interaction.output_text or ""


def create_chat_session():
    """Create a chat session with conversation history."""

    client = get_client()

    return client.chats.create(
        model=GEMINI_MODEL,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )
