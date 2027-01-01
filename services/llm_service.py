from pydantic import BaseModel
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL
from typing import TypeVar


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


def generate_response(
    prompt: str,
    system_instruction: str | None = None
) -> str:
    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    client = get_client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        )
    )

    if not response.text:
        raise ValueError("No response generated.")

    return response.text


T = TypeVar("T", bound=BaseModel)
def generate_structured_response(
    prompt: str,
    schema: type[T]
) -> T:

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    client = get_client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=schema
        )
    )

    if not response.text:
        raise ValueError("No response generated.")

    return schema.model_validate_json(
        response.text
    )