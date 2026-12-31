
from google.genai import errors
from services.llm_service import create_chat_session


def display_welcome():
    """Display application information and commands."""

    print("=" * 45)
    print("AI Research & Study Assistant v0.2")
    print("=" * 45)

    print("Your personal academic learning assistant.")
    print("Ask me any academic question.")
    print("Get help with concepts and study planning.")

    print("\nAvailable commands:")
    print("  clear - Reset conversation history")
    print("  exit  - Close the application")
    print("=" * 45)


def get_user_input() -> str:
    """Collect and validate user input."""

    while True:
        question = input("\nYou: ").strip()

        if question:
            return question

        print("Please enter a valid question or command.")


def handle_api_error(error: errors.APIError) -> None:
    """Display a safe and user-friendly API error."""

    messages = {
        400: "Unable to process your request.",
        401: "Authentication failed. Check your API configuration.",
        403: "Access to the AI service was denied.",
        404: "The configured AI model is unavailable or invalid.",
        429: "API rate limit or quota reached. Please try again later.",
        500: "The AI service encountered an internal error.",
        502: "The AI service received an invalid server response.",
        503: "The AI service is busy. Please try again later.",
        504: "The AI service timed out. Please try again."
    }

    message = messages.get(
        error.code,
        "Unable to complete your request. Please try again."
    )

    print(f"\nAI Error ({error.code}): {message}")


def run_chatbot():
    """Manage continuous conversations with Gemini."""

    try:
        chat = create_chat_session()

    except ValueError:
        print("\nMissing or invalid AI configuration.")
        print("Please check your .env file.")
        return

    except errors.APIError as error:
        handle_api_error(error)
        return

    except Exception:
        print("\nUnable to initialize the AI service.")
        return

    while True:
        question = get_user_input()
        command = question.lower()

        if command == "exit":
            print("\nGoodbye! Happy studying!")
            break

        elif command == "clear":

            try:
                chat = create_chat_session()
                print("Conversation history cleared.")

            except errors.APIError as error:
                handle_api_error(error)

            except Exception:
                print("Unable to reset the conversation.")

            continue

        else:
            print("\nAI is thinking...", flush=True)

            try:
                response = chat.send_message(question)

                answer = response.text

                if answer and answer.strip():
                    print(f"\nAI: {answer}")

                else:
                    print("\nAI did not generate a text response.")
                    print("Please try rephrasing your question.")

            except errors.APIError as error:
                handle_api_error(error)

            except Exception:
                print("\nAn unexpected error occurred.")
                print("Please check your connection and try again.")


def main():
    """Application entry point."""

    display_welcome()

    try:
        run_chatbot()

    except (KeyboardInterrupt, EOFError):
        print("\n\nGoodbye! Happy studying!")


if __name__ == "__main__":
    main()
