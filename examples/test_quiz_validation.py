from tools.quiz_generator import generate_quiz


def main():

    test_cases = [
        ("", 5),
        ("   ", 5),
        ("Machine Learning", 0),
        ("Machine Learning", -1),
        ("Machine Learning", 11),
        ("Machine Learning", 3.5),
        ("Machine Learning", "5"),
        ("Machine Learning", True)
    ]

    for index, (text, count) in enumerate(
        test_cases, start=1
    ):
        try:
            generate_quiz(text, count)

            print(f"TC{index}: FAILED")

        except ValueError as error:
            print(f"TC{index}: PASSED - {error}")


if __name__ == "__main__":
    main()