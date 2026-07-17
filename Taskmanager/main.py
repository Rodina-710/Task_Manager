from services.task_manager import TaskManager

from utils.display import (
    print_title,
    print_menu,
    display_tasks,
    success,
    error,
    info
)

from utils.validators import (
    get_non_empty,
    get_integer,
    get_priority,
    get_date
)


manager = TaskManager()


while True:

    print_title()

    print_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":

        title = get_non_empty("Title: ")

        description = get_non_empty("Description: ")

        category = get_non_empty("Category: ")

        priority = get_priority()

        due_date = get_date()

        manager.add_task(
            title,
            description,
            category,
            priority,
            due_date
        )

        success("Task added successfully!")

    elif choice == "2":

        display_tasks(manager.get_all_tasks())

    elif choice == "3":

        task_id = get_integer("Task ID: ")

        title = get_non_empty("New Title: ")

        description = get_non_empty("New Description: ")

        category = get_non_empty("New Category: ")

        priority = get_priority()

        due_date = get_date()

        if manager.update_task(
            task_id,
            title,
            description,
            category,
            priority,
            due_date
        ):
            success("Task updated successfully!")

        else:
            error("Task not found.")

    elif choice == "4":

        task_id = get_integer("Task ID: ")

        confirm = input(
            "Are you sure? (y/n): "
        ).lower()

        if confirm == "y":

            if manager.delete_task(task_id):
                success("Task deleted.")

            else:
                error("Task not found.")

    elif choice == "5":

        task_id = get_integer("Task ID: ")

        if manager.complete_task(task_id):
            success("Task completed!")

        else:
            error("Task not found.")

    elif choice == "6":

        keyword = input("Search: ")

        display_tasks(
            manager.search_tasks(keyword)
        )

    elif choice == "7":

        status = input(
            "Status (All/Pending/Completed): "
        )

        display_tasks(
            manager.filter_tasks(status)
        )

    elif choice == "8":

        stats = manager.get_statistics()

        info(f"Total Tasks      : {stats['total']}")
        info(f"Completed Tasks  : {stats['completed']}")
        info(f"Pending Tasks    : {stats['pending']}")
        info(f"Progress         : {stats['percentage']}%")

    elif choice == "9":

        print("Goodbye 👋")

        break

    else:

        error("Invalid choice.")

    input("\nPress Enter to continue...")