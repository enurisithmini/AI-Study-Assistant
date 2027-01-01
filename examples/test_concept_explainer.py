from tools.concept_explainer import explain_concept


def main():
    topic = input("Enter academic topic: ")

    difficulty = input(
        "Enter difficulty (beginner/intermediate/advanced): "
    )

    try:
        explanation = explain_concept(topic, difficulty)

        print("\n" + "=" * 45)
        print("CONCEPT EXPLANATION")
        print("=" * 45)

        print(explanation)

    except ValueError as error:
        print(f"Validation error: {error}")

    except Exception as error:
        print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()