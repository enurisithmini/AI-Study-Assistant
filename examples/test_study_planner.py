from datetime import date, timedelta
from pprint import pprint
from tools.study_planner import create_study_plan


def main():

    exam_date = (
        date.today() + timedelta(days=7)
    ).isoformat()

    plan = create_study_plan(
        subject="Applied Machine Learning",
        hours=12,
        exam_date=exam_date,
        topics=[
            "Linear Regression",
            "K-Nearest Neighbours",
            "Decision Trees",
            "Support Vector Machines"
        ]
    )

    pprint(plan)


if __name__ == "__main__":
    main()