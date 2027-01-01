from services.llm_service import generate_response
from prompts.study_prompts import SUMMARY_PROMPT


def summarize_notes(text: str) -> str:

    # Normalize input
    text = text.strip()

    # Validate input
    if not text:
        raise ValueError("Lecture material cannot be empty.")

    prompt = SUMMARY_PROMPT.format(
        text=text
    )

    return generate_response(prompt)