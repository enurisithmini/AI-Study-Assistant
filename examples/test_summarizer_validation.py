from tools.summarizer import summarize_notes


def main():

    test_cases = [
        "",
        "   ",
        "\n\n",
        "\t\t"
    ]

    for index, text in enumerate(test_cases, start=1):

        try:
            summarize_notes(text)
            print(f"TC{index}: FAILED")

        except ValueError as error:
            print(f"TC{index}: PASSED - {error}")


if __name__ == "__main__":
    main()