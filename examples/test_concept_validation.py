from tools.concept_explainer import explain_concept


def main():
    test_cases = [
        ("", "beginner"),
        ("   ", "beginner"),
        ("KNN", ""),
        ("KNN", "expert"),
        ("KNN", "   ")
    ]

    for topic, difficulty in test_cases:
        try:
            explain_concept(topic, difficulty)
            print("FAILED: Invalid input was accepted.")

        except ValueError as error:
            print(f"PASSED: {error}")


if __name__ == "__main__":
    main()