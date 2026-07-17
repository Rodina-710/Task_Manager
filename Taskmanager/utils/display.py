from colorama import Fore, Style, init
from tabulate import tabulate

init(autoreset=True)


def print_title():
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + "               TASK MANAGER SYSTEM")
    print(Fore.CYAN + "=" * 60)


def print_menu():
    print(Fore.YELLOW + "\nChoose an option:")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Search Tasks")
    print("7. Filter Tasks")
    print("8. Statistics")
    print("9. Exit")


def display_tasks(tasks):
    if not tasks:
        print(Fore.RED + "\nNo tasks found.")
        return

    table = []

    for task in tasks:
        table.append([
            task["id"],
            task["title"],
            task["category"],
            task["priority"],
            task["status"],
            task["due_date"]
        ])

    print()
    print(tabulate(
        table,
        headers=[
            "ID",
            "Title",
            "Category",
            "Priority",
            "Status",
            "Due Date"
        ],
        tablefmt="grid"
    ))


def success(message):
    print(Fore.GREEN + message)


def error(message):
    print(Fore.RED + message)


def info(message):
    print(Fore.CYAN + message)