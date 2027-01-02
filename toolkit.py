from unittest import result

from tools.concept_explainer import explain_concept
from tools.summarizer import summarize_notes
from tools.quiz_generator import generate_quiz
from tools.study_planner import create_study_plan
from study_planner import (
    get_student_details,
    get_available_hours,
    get_exam_date,
    get_topics,
    display_study_plan
)
from app import main as run_chatbot
from tools.document_qa import (
    prepare_document,
    ask_document
)


def display_menu():
    print("\n" + "=" * 45)
    print("AI STUDY TOOLKIT v0.4")
    print("=" * 45)

    #Display all seven menu options
    print("1. Explain a concept")
    print("2. Summarize notes")
    print("3. Generate a quiz")
    print("4. Create a study plan")
    print("5. Run the chatbot")
    print("6. Ask questions about a PDF")
    print("7. Exit")


def handle_concept_explainer():

    topic = input("Enter academic topic: ")

    difficulty = input(
        "Difficulty (beginner/intermediate/advanced): "
    )

    #  Use beginner if difficulty is empty
    if not difficulty.strip():
        difficulty = "beginner"

    #Call explain_concept()
    explanation = explain_concept(topic, difficulty)

    #Display the explanation
    print("\n" + "=" * 45)
    print("AI CONCEPT EXPLANATION")
    print("=" * 45)
    print(explanation)


def get_multiline_input():

    print("Enter your study material.")
    print("Type END on a separate line when finished.")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    return "\n".join(lines)


def handle_summarizer():

    text = get_multiline_input()

    # The summarize_notes function takes a string as input and returns a summary.
    summary = summarize_notes(text)

    # Display the generated summary
    print("Generated Summary:")
    print(summary)


def handle_quiz_generator():

    text = get_multiline_input()

    number_of_questions = input(
        "Number of questions (1-10, default 5): "
    ).strip()

    #Use 5 if the input is empty
    if not number_of_questions:
        number_of_questions = 5

    #Convert the input to an integer
    number_of_questions = int(number_of_questions)

    # The generate_quiz function takes a string and an integer as input and returns a list of questions.
    quiz = generate_quiz(text, number_of_questions)

    # Display quiz
    print("\n" + "=" * 45)
    print("ACADEMIC QUIZ")
    print("=" * 45)

    for i, question in enumerate(
        quiz.questions, start=1
    ):

        print(f"\nQuestion {i}")
        print(question.question)

        # Display answer options
        for j, option in enumerate(
            question.options, start=1
        ):
            print(f"{j}. {option}")

        # Retrieve correct answer
        correct_option = question.options[
            question.correct_answer
        ]

        print(f"\nCorrect answer: {correct_option}")
        print(f"Explanation: {question.explanation}")


def handle_study_planner():

    student = get_student_details()

    hours = get_available_hours()
    exam_date = get_exam_date()
    topics = get_topics()

    # Call create_study_plan()
    plan = create_study_plan(
        student["subject"],
        hours,
        exam_date,
        topics
    )

    # Display a personalized message
    print(f"\nHere is your study plan, {student['name']}!") 

    # Call display_study_plan function
    display_study_plan(plan)


def handle_document_qa():

    file_path = input(
        "Enter the path to the PDF document: "
    ).strip()

    if not file_path:
        raise ValueError("PDF path cannot be empty.")

    print("\nProcessing document...")

    # Build the index only once
    index = prepare_document(file_path)

    print("\nDocument indexed successfully!")
    print("Type 'back' to return to the main menu.")

    while True:

        question = input(
            "\nEnter your question: "
        ).strip()

        # Return to main menu
        if question.lower() in ("back", "exit"):
            print("Returning to main menu...")
            break

        # Validate question
        if not question:
            print("Question cannot be empty. Please try again.")
            continue

        try:

            # Ask a question using the existing index
            result = ask_document(index, question)

            answer = result["answer"]
            sources = result["sources"]

            # Display the generated answer
            print("\nAI Answer:")
            print(answer)

            # Display retrieved sources
            print("\nRetrieved sources:")

            if not sources:
                print("No sources available.")

            for source in sources:

                score = source["score"]

                score_text = (
                    f"{score:.4f}"
                    if score is not None
                    else "N/A"
                )

                print(
                    f"[Source {source['source_id']}] "
                    f"{source['file_name']} | "
                    f"Page: {source['page_number']} | "
                    f"Score: {score_text}"
                )

        except ValueError as error:
            print(f"\nValidation error: {error}")

        except Exception as error:
            print(f"\nAn error occurred: {error}")


def main():

    while True:

        display_menu()

        choice = input("Select an option: ").strip()

        try:

            if choice == "1":
                handle_concept_explainer()

            elif choice == "2":
                handle_summarizer()

            elif choice == "3":
                handle_quiz_generator()

            elif choice == "4":
                handle_study_planner()

            elif choice == "5":
                run_chatbot()

            elif choice == "6":
                handle_document_qa()

            elif choice == "7":
                print("Thank you for using AI Study Toolkit!")
                break

            else:
                print("Invalid option. Please try again.")

        except ValueError as error:
            print(f"\nValidation error: {error}")

        except Exception as error:
            print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()



