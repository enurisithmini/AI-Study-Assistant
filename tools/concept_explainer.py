from services.llm_service import generate_response
from prompts.study_prompts import CONCEPT_EXPLAINER_PROMPT


def explain_concept(
    topic: str,
    difficulty: str = "beginner"
) -> str:

    valid_difficulties = (
        "beginner",
        "intermediate",
        "advanced"
    )

    # Normalize inputs
    topic = topic.strip()
    difficulty = difficulty.strip().lower()

    # Validate topic
    if not topic:
        raise ValueError("Topic cannot be empty.")

    # Validate difficulty
    if not difficulty:
        raise ValueError("Difficulty cannot be empty.")

    if difficulty not in valid_difficulties:
        raise ValueError(
            "Difficulty must be beginner, intermediate or advanced."
        )

    # Construct prompt
    prompt = CONCEPT_EXPLAINER_PROMPT.format(
        topic=topic,
        difficulty=difficulty
    )

    return generate_response(prompt)