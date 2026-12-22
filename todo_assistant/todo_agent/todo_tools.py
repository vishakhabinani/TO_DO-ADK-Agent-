
import json
from pathlib import Path

# Location of our JSON database
TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load existing tasks from the JSON file."""

    if not TASKS_FILE.exists():
        return []

    with open(TASKS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    """Save tasks to the JSON file."""

    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task(title: str, due_date: str = None) -> dict:
    """
    Add a new task to the to-do list.

    Args:
        title: Description of the task.
        due_date: Optional due date for the task.

    Returns:
        A dictionary containing the newly created task.
    """

    if not title or not title.strip():
        return {"status": "error", "message": "Task title cannot be empty."}

    try:
        tasks = load_tasks()

        new_id = max(
            (task["id"] for task in tasks),
            default=0
        ) + 1

        new_task = {
            "id": new_id,
            "title": title.strip(),
            "due_date": due_date,
            "completed": False
        }

        tasks.append(new_task)
        save_tasks(tasks)

        return {
            "status": "success",
            "message": "Task added successfully.",
            "task": new_task
        }

    except (OSError, ValueError, KeyError, TypeError) as error:
        return {
            "status": "error",
            "message": f"Could not save task: {error}"
        }

def list_tasks(status: str = "all") -> dict:
    """
    Retrieve tasks from the to-do list.

    Args:
        status: Filter tasks by 'all', 'pending', or 'completed'.

    Returns:
        A dictionary containing the matching tasks.
    """

    try:
        tasks = load_tasks()

        status = status.lower().strip()

        if status not in ["all", "pending", "completed"]:
            return {
                "status": "error",
                "message": "Invalid filter. Use all, pending, or completed."
            }

        if status == "pending":
            tasks = [
                task for task in tasks
                if not task["completed"]
            ]

        elif status == "completed":
            tasks = [
                task for task in tasks
                if task["completed"]
            ]

        return {
            "status": "success",
            "count": len(tasks),
            "tasks": tasks
        }

    except (OSError, ValueError, KeyError, TypeError) as error:
        return {
            "status": "error",
            "message": f"Could not retrieve tasks: {error}"
        }

def complete_task(task_id: int) -> dict:
    """
    Mark an existing task as completed.

    Args:
        task_id: The ID of the task to mark as completed.

    Returns:
        A dictionary containing the updated task or an error.
    """

    try:
        tasks = load_tasks()

        for task in tasks:
            if task["id"] == task_id:

                if task["completed"]:
                    return {
                        "status": "success",
                        "message": "This task is already completed.",
                        "task": task
                    }

                task["completed"] = True
                save_tasks(tasks)

                return {
                    "status": "success",
                    "message": "Task marked as completed!",
                    "task": task
                }

        return {
            "status": "error",
            "message": f"No task found with ID {task_id}."
        }

    except (OSError, ValueError, KeyError, TypeError) as error:
        return {
            "status": "error",
            "message": f"Could not complete task: {error}"
        }

def delete_task(task_id: int) -> dict:
    """
    Delete an existing task from the to-do list.

    Args:
        task_id: The ID of the task to delete.

    Returns:
        A dictionary confirming deletion or reporting an error.
    """

    try:
        tasks = load_tasks()

        for task in tasks:
            if task["id"] == task_id:

                deleted_task = task.copy()

                tasks.remove(task)
                save_tasks(tasks)

                return {
                    "status": "success",
                    "message": "Task deleted successfully.",
                    "deleted_task": deleted_task
                }

        return {
            "status": "error",
            "message": f"No task found with ID {task_id}."
        }

    except (OSError, ValueError, KeyError, TypeError) as error:
        return {
            "status": "error",
            "message": f"Could not delete task: {error}"
        }
