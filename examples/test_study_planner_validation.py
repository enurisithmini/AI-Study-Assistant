from datetime import date, timedelta
from tools.study_planner import create_study_plan


def main():

    future_date = (
        date.today() + timedelta(days=7)
    ).isoformat()

    past_date = (
        date.today() - timedelta(days=1)
    ).isoformat()

    test_cases = [
        ("", 10, future_date, ["KNN"]),
        ("   ", 10, future_date, ["KNN"]),
        ("AML", 0, future_date, ["KNN"]),
        ("AML", -5, future_date, ["KNN"]),
        ("AML", "10", future_date, ["KNN"]),
        ("AML", float("inf"), future_date, ["KNN"]),
        ("AML", float("nan"), future_date, ["KNN"]),
        ("AML", 10, past_date, ["KNN"]),
        ("AML", 10, "invalid-date", ["KNN"]),
        ("AML", 10, future_date, []),
        ("AML", 10, future_date, [""]),
        ("AML", 10, future_date, ["   "]),
        ("AML", 10, future_date, [123]),
        ("AML", 10, future_date, "KNN"),
        ("AML", True, future_date, ["KNN"])
    ]

    for index, args in enumerate(test_cases, start=1):

        try:
            create_study_plan(*args)
            print(f"TC{index}: FAILED")

        except ValueError as error:
            print(f"TC{index}: PASSED - {error}")


if __name__ == "__main__":
    main()