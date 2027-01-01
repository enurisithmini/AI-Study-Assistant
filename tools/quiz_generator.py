from pydantic import BaseModel, Field

from services.llm_service import (
    generate_structured_response
)

from prompts.study_prompts import QUIZ_PROMPT

class Question(BaseModel):

    question: str

    options: list[str] = Field(
        min_length=4,
        max_length=4
    )

    correct_answer: int = Field(
        ge=0,
        le=3
    )

    explanation: str

class Quiz(BaseModel):

    questions: list[Question]



def generate_quiz(
    text: str,
    number_of_questions: int = 5
) -> Quiz:

    # Validate text and question count
    text = text.strip()
    if not text:
        raise ValueError("Study material cannot be empty.")

    if type(number_of_questions) is not int:
            raise ValueError("Number of questions must be an integer.")

    if number_of_questions <= 0:
        raise ValueError("Number of questions must be a positive integer.")

    if number_of_questions > 10:
        raise ValueError("Number of questions cannot exceed 10.")

    prompt = QUIZ_PROMPT.format(
        text=text,
        number_of_questions=number_of_questions
    )

    quiz = generate_structured_response(
        prompt,
        Quiz
    )

    if len(quiz.questions) != number_of_questions:
        raise ValueError(
            "Incorrect number of questions generated."
        )

    return quiz