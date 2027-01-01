from tools.summarizer import summarize_notes


def main():

    lecture_notes = """
    Supervised learning is a machine learning approach
    that uses labelled training data.

    Classification predicts discrete categories,
    while regression predicts continuous numerical values.

    Common supervised learning algorithms include
    Linear Regression, Logistic Regression,
    Decision Trees and K-Nearest Neighbours.

    Model performance is evaluated using appropriate
    metrics. Classification may use accuracy,
    precision, recall and F1-score.

    Regression may use Mean Absolute Error
    and Mean Squared Error.

    Overfitting occurs when a model learns the training
    data too closely and performs poorly on unseen data.
    """

    try:
        summary = summarize_notes(lecture_notes)

        print("=" * 45)
        print("LECTURE SUMMARY")
        print("=" * 45)

        print(summary)

    except ValueError as error:
        print(f"Validation error: {error}")

    except Exception as error:
        print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()