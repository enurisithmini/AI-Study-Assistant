
import unittest

from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from unittest.mock import Mock, patch

from google.genai import errors

from app import handle_api_error, run_chatbot


def create_mock_error(code):
    """Create a simulated API error."""

    error_class = (
        errors.ServerError
        if code >= 500
        else errors.ClientError
    )

    return error_class(
        code,
        {
            "error": {
                "code": code,
                "message": "Simulated API error"
            }
        }
    )


class TestErrorHandling(unittest.TestCase):

    def test_api_error_messages(self):
        """Verify user-friendly messages for API errors."""

        test_cases = {
            400: "Unable to process",
            401: "Authentication failed",
            403: "Access to the AI service was denied",
            404: "model is unavailable",
            429: "rate limit or quota",
            500: "internal error",
            503: "AI service is busy",
            504: "timed out",
            418: "Unable to complete your request"
        }

        for code, expected_message in test_cases.items():

            with self.subTest(code=code):

                output = StringIO()

                with redirect_stdout(output):
                    handle_api_error(
                        create_mock_error(code)
                    )

                self.assertIn(
                    expected_message,
                    output.getvalue()
                )

    def test_missing_configuration(self):
        """Verify missing configuration is handled."""

        output = StringIO()

        with patch(
            "app.create_chat_session",
            side_effect=ValueError("Missing configuration")
        ):
            with redirect_stdout(output):
                run_chatbot()

        self.assertIn(
            "Missing or invalid AI configuration",
            output.getvalue()
        )

    def test_continue_after_api_failure(self):
        """Verify chatbot recovers after a 503 error."""

        mock_chat = Mock()

        mock_chat.send_message.side_effect = [
            create_mock_error(503),
            SimpleNamespace(
                text="Python is a programming language."
            )
        ]

        output = StringIO()

        with patch(
            "app.create_chat_session",
            return_value=mock_chat
        ):
            with patch(
                "app.get_user_input",
                side_effect=[
                    "Explain machine learning.",
                    "Explain Python.",
                    "exit"
                ]
            ):
                with redirect_stdout(output):
                    run_chatbot()

        result = output.getvalue()

        self.assertIn("AI service is busy", result)
        self.assertIn(
            "Python is a programming language.",
            result
        )
        self.assertIn("Goodbye", result)

        self.assertEqual(
            mock_chat.send_message.call_count,
            2
        )

    def test_empty_ai_response(self):
        """Verify empty AI responses are handled."""

        mock_chat = Mock()

        mock_chat.send_message.return_value = (
            SimpleNamespace(text="")
        )

        output = StringIO()

        with patch(
            "app.create_chat_session",
            return_value=mock_chat
        ):
            with patch(
                "app.get_user_input",
                side_effect=["Explain Python.", "exit"]
            ):
                with redirect_stdout(output):
                    run_chatbot()

        self.assertIn(
            "AI did not generate a text response",
            output.getvalue()
        )

    def test_clear_conversation(self):
        """Verify clear creates a new chat session."""

        first_chat = Mock()
        second_chat = Mock()

        first_chat.send_message.return_value = (
            SimpleNamespace(text="First response")
        )

        second_chat.send_message.return_value = (
            SimpleNamespace(text="Second response")
        )

        output = StringIO()

        with patch(
            "app.create_chat_session",
            side_effect=[first_chat, second_chat]
        ) as mock_create:

            with patch(
                "app.get_user_input",
                side_effect=[
                    "First question",
                    "clear",
                    "Second question",
                    "exit"
                ]
            ):
                with redirect_stdout(output):
                    run_chatbot()

        self.assertEqual(mock_create.call_count, 2)

        first_chat.send_message.assert_called_once_with(
            "First question"
        )

        second_chat.send_message.assert_called_once_with(
            "Second question"
        )

        self.assertIn(
            "Conversation history cleared",
            output.getvalue()
        )

    def test_unexpected_error(self):
        """Verify unexpected errors do not crash the app."""

        mock_chat = Mock()

        mock_chat.send_message.side_effect = (
            RuntimeError("Simulated connection failure")
        )

        output = StringIO()

        with patch(
            "app.create_chat_session",
            return_value=mock_chat
        ):
            with patch(
                "app.get_user_input",
                side_effect=["Explain Python.", "exit"]
            ):
                with redirect_stdout(output):
                    run_chatbot()

        self.assertIn(
            "An unexpected error occurred",
            output.getvalue()
        )

        self.assertIn("Goodbye", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
