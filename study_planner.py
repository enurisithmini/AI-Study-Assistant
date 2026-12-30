from datetime import datetime, date
import math

def get_student_details():
    name = input("Enter your name: ").strip()
    while not name:
        print("Name cannot be empty. Please enter your name.")
        name = input("Enter your name: ").strip()

    subject = input("Enter your subject: ").strip()
    while not subject:
        print("Subject cannot be empty. Please enter your subject.")
        subject = input("Enter your subject: ").strip()

    student_details = {
        "name": name,
        "subject": subject
    }
    return student_details


def get_available_hours():
    while True:
        try:
            hours = float(input("Enter available study hours: "))

            if not math.isfinite(hours) or hours <= 0:
                print("Please enter a positive, finite number.")
                continue

            return hours

        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_exam_date():
    while True:
        exam_date_str = input(
            "Enter your exam date (YYYY-MM-DD): "
        ).strip()

        try:
            exam_date = datetime.strptime(
                exam_date_str, "%Y-%m-%d"
            ).date()

            if exam_date < date.today():
                print("Exam date cannot be in the past.")
                continue

            return exam_date.isoformat()

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")        


def get_topics():
    topics = []
    print("Enter your topics (type 'done' when finished):")
    while True:
        topic = input(f"Topic {len(topics) + 1}: ").strip()

        if topic.lower() == 'done':
            if not topics:
                print("You must enter at least one topic.")
                continue
            break
        elif topic:
            topics.append(topic)
        else:
            print("Topic cannot be empty. Please enter a valid topic.")
    return topics


def create_study_plan(subject, hours, exam_date, topics):

    if not math.isfinite(hours) or hours <= 0:
        raise ValueError("Study hours must be positive and finite.")

    if not topics:
        raise ValueError("At least one topic is required.")

    hours_per_topic = hours / len(topics)

    schedule = []

    for topic in topics:
        topic_plan = {
            "topic": topic,
            "hours": hours_per_topic
        }

        schedule.append(topic_plan)

    study_plan = {
        "subject": subject,
        "total_hours": hours,
        "exam_date": exam_date,
        "schedule": schedule
    }

    return study_plan


def display_study_plan(plan):
    print("\n" + "=" * 45)
    print("YOUR STUDY PLAN")
    print("=" * 45)

    print(f"Subject: {plan['subject']}")
    print(f"Exam Date: {plan['exam_date']}")
    print(f"Number of Topics: {len(plan['schedule'])}")

    print("\nSchedule:")
    print("-" * 45)

    for index, item in enumerate(plan["schedule"], start=1):
        print(f"{index}. {item['topic']}: {item['hours']:.2f} hours")

    print("-" * 45)
    print(f"Total Study Time: {plan['total_hours']:.2f} hours")
    print("=" * 45)
    

def main():
    print("=" * 45)
    print("AI STUDY PLANNER v1.0")
    print("=" * 45)

    # Collect student information
    student = get_student_details()

    # Collect study requirements
    hours = get_available_hours()
    exam_date = get_exam_date()
    topics = get_topics()

    # Generate the study plan
    plan = create_study_plan(
        student["subject"],
        hours,
        exam_date,
        topics
    )

    # Display the study plan
    print(f"\nHere is your study plan, {student['name']}!")
    display_study_plan(plan)


if __name__ == "__main__":
    main()

