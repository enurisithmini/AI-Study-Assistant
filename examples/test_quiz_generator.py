from tools.quiz_generator import generate_quiz


def main():

    study_material = """
    Supervised learning uses labelled training data.

    Classification predicts discrete categories,
    while regression predicts continuous values.

    K-Nearest Neighbours classifies new samples
    based on nearby training examples.

    Decision Trees make predictions by splitting
    data based on feature values.

    Overfitting occurs when a model performs well
    on training data but poorly on unseen data.

    Accuracy, precision, recall and F1-score are
    common classification evaluation metrics.
    """

    try:
        quiz = generate_quiz(study_material, 3)

        print("=" * 45)
        print("ACADEMIC QUIZ")
        print("=" * 45)

        for index, question in enumerate(
            quiz.questions, start=1
        ):
            print(f"\nQuestion {index}")
            print(question.question)

            for option_index, option in enumerate(
                question.options
            ):
                print(f"{option_index + 1}. {option}")

            correct_option = question.options[
                question.correct_answer
            ]

            print(f"\nCorrect answer: {correct_option}")
            print(f"Explanation: {question.explanation}")

    except ValueError as error:
        print(f"Validation error: {error}")

    except Exception as error:
        print(f"Generation error: {error}")


if __name__ == "__main__":
    main()