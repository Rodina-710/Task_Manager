from datetime import datetime


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty.")


def get_integer(prompt):
    while True:

        try:
            return int(input(prompt))

        except ValueError:
            print("Please enter a valid number.")


def get_priority():

    priorities = ["Low", "Medium", "High"]

    while True:

        value = input(
            "Priority (Low/Medium/High): "
        ).title()

        if value in priorities:
            return value

        print("Invalid priority.")


def get_date():

    while True:

        value = input(
            "Due Date (YYYY-MM-DD): "
        )

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value

        except ValueError:
            print("Invalid date format.")