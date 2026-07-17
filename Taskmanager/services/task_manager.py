from datetime import datetime

from models.tasks import Task
from services.storage import load_tasks, save_tasks


class TaskManager:
    """Handles all task-related operations."""

    def __init__(self):
        self.tasks = load_tasks()

    # ------------------------
    # Prvate Methods
    # ------------------------

    def _save(self):
        save_tasks(self.tasks)

    def _generate_id(self):
        """Generate a unique ID."""

        if not self.tasks:
            return 1

        return max(task["id"] for task in self.tasks) + 1

    def _find_task(self, task_id):
        """Return the task with the given ID."""

        for task in self.tasks:
            if task["id"] == task_id:
                return task

        return None

    # ------------------------
    # CRUD Operations
    # ------------------------

    def add_task(
        self,
        title,
        description,
        category,
        priority,
        due_date
    ):

        task = Task(
            id=self._generate_id(),
            title=title,
            description=description,
            category=category,
            priority=priority,
            status="Pending",
            created_at=datetime.now().strftime("%Y-%m-%d %H:%M"),
            due_date=due_date
        )

        self.tasks.append(task.to_dict())
        self._save()

    def get_all_tasks(self):
        return self.tasks

    def update_task(
        self,
        task_id,
        title,
        description,
        category,
        priority,
        due_date
    ):

        task = self._find_task(task_id)

        if task is None:
            return False

        task["title"] = title
        task["description"] = description
        task["category"] = category
        task["priority"] = priority
        task["due_date"] = due_date

        self._save()

        return True

    def delete_task(self, task_id):

        task = self._find_task(task_id)

        if task is None:
            return False

        self.tasks.remove(task)

        self._save()

        return True

    def complete_task(self, task_id):

        task = self._find_task(task_id)

        if task is None:
            return False

        task["status"] = "Completed"

        self._save()

        return True

    # ------------------------
    # Search
    # ------------------------

    def search_tasks(self, keyword):

        keyword = keyword.lower()

        return [
            task
            for task in self.tasks
            if keyword in task["title"].lower()
        ]

    # ------------------------
    # Filter
    # ------------------------

    def filter_tasks(self, status):

        if status.lower() == "all":
            return self.tasks

        return [
            task
            for task in self.tasks
            if task["status"].lower() == status.lower()
        ]

    # ------------------------
    # Statistics
    # ------------------------

    def get_statistics(self):

        total = len(self.tasks)

        completed = sum(
            task["status"] == "Completed"
            for task in self.tasks
        )

        pending = total - completed

        percentage = (
            completed / total * 100
            if total > 0 else 0
        )

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "percentage": round(percentage, 2)
        }