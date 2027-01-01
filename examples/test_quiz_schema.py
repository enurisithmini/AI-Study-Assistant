from pydantic import ValidationError
from tools.quiz_generator import Question


def main():

    test_cases = [
        {
            "question": "What is KNN?",
            "options": ["A", "B", "C"],
            "correct_answer": 0,
            "explanation": "Example explanation."
        },
        {
            "question": "What is KNN?",
            "options": ["A", "B", "C", "D"],
            "correct_answer": 4,
            "explanation": "Example explanation."
        },
        {
            "question": "What is KNN?",
            "options": ["A", "B", "C", "D"],
            "correct_answer": -1,
            "explanation": "Example explanation."
        }
    ]

    for index, data in enumerate(test_cases, start=1):

        try:
            Question.model_validate(data)

            print(f"TC{index}: FAILED")

        except ValidationError:
            print(f"TC{index}: PASSED")


if __name__ == "__main__":
    main()