import math
from datetime import datetime, date


def create_study_plan(
    subject: str,
    hours: float,
    exam_date: str,
    topics: list[str]
) -> dict:

    # Validate subject
    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Subject cannot be empty and must be a string.")

    subject = subject.strip()

    # Validate hours type
    if type(hours) not in (int, float):
        raise ValueError("Study hours must be a number.")

    # Validate hours value
    if not math.isfinite(hours) or hours <= 0:
        raise ValueError("Study hours must be positive and finite.")

    # Validate exam date
    if not isinstance(exam_date, str):
        raise ValueError("Exam date must be a string.")

    try:
        parsed_date = datetime.strptime(
            exam_date.strip(), "%Y-%m-%d"
        ).date()

    except ValueError:
        raise ValueError(
            "Invalid exam date. Use YYYY-MM-DD format."
        )

    if parsed_date < date.today():
        raise ValueError("Exam date cannot be in the past.")

    # Validate topics
    if not isinstance(topics, list) or not topics:
        raise ValueError("At least one topic is required.")

    for topic in topics:
        if not isinstance(topic, str) or not topic.strip():
            raise ValueError("Every topic must be a non-empty string.")

    topics = [topic.strip() for topic in topics]

    # Calculate time allocation
    hours_per_topic = hours / len(topics)

    schedule = []

    for topic in topics:
        topic_plan = {
            "topic": topic,
            "hours": hours_per_topic
        }

        schedule.append(topic_plan)

    # Return structured study plan
    study_plan = {
        "subject": subject,
        "total_hours": hours,
        "exam_date": parsed_date.isoformat(),
        "schedule": schedule
    }

    return study_plan