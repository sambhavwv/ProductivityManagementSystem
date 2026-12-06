import pandas as pd
import os
from datetime import datetime
import math

FILE_PATH = "data/tasks.csv"

COLUMNS = [
    "Task_ID",
    "Task_Name",
    "Category",
    "Priority",
    "Status",
    "Hours_Spent",
    "Date"
]

VALID_CATEGORIES = ["Study", "Personal", "Work", "Health"]
VALID_PRIORITIES = ["Low", "Medium", "High"]


def load_tasks():
    try:
        if os.path.exists(FILE_PATH):
            return pd.read_csv(FILE_PATH)
        return pd.DataFrame(columns=COLUMNS)
    except (OSError, pd.errors.ParserError) as error:
        print("Error loading tasks:", error)
        return pd.DataFrame(columns=COLUMNS)


def save_tasks(tasks):
    try:
        os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
        tasks.to_csv(FILE_PATH, index=False)
    except OSError as error:
        print("Error saving tasks:", error)


def add_task(tasks):
    try:
        name = input("Enter task name: ").strip()

        if not name:
            raise ValueError("Task name cannot be empty!")

        category = input("Enter category (Study/Personal/Work/Health): ").strip().title()

        if category not in VALID_CATEGORIES:
            raise ValueError("Invalid category!")

        priority = input("Enter priority (Low/Medium/High): ").strip().title()

        if priority not in VALID_PRIORITIES:
            raise ValueError("Invalid priority!")

        hours = float(input("Enter hours spent: "))

        if not math.isfinite(hours) or hours <= 0:
            raise ValueError("Hours must be a positive number!")

        date = input("Enter date (YYYY-MM-DD): ").strip()
        datetime.strptime(date, "%Y-%m-%d")

        task_id = int(tasks["Task_ID"].max()) + 1 if not tasks.empty else 1

        new_task = {
            "Task_ID": task_id,
            "Task_Name": name,
            "Category": category,
            "Priority": priority,
            "Status": "Pending",
            "Hours_Spent": hours,
            "Date": date
        }

        tasks = pd.concat(
            [tasks, pd.DataFrame([new_task])],
            ignore_index=True
        )

        save_tasks(tasks)
        print("\nTask added successfully!")

    except ValueError as error:
        print("\nInvalid input:", error)
    except (TypeError, KeyError) as error:
        print("\nUnable to add task:", error)

    return tasks


def view_tasks(tasks):
    print("\n========== ALL TASKS ==========")

    if tasks.empty:
        print("No tasks available.")
    else:
        print(tasks.to_string(index=False))


def search_task(tasks):
    name = input("Enter task name to search: ").strip()

    if not name:
        print("Search name cannot be empty.")
        return

    result = tasks[
        tasks["Task_Name"].str.contains(
            name, case=False, na=False, regex=False
        )
    ]

    if result.empty:
        print("No matching task found.")
    else:
        print(result.to_string(index=False))


def mark_completed(tasks):
    try:
        task_id = int(input("Enter Task ID: "))

        if task_id in tasks["Task_ID"].values:
            tasks.loc[tasks["Task_ID"] == task_id, "Status"] = "Completed"
            save_tasks(tasks)
            print("Task marked as completed!")
        else:
            print("Task not found.")

    except ValueError:
        print("Invalid Task ID. Please enter a number.")

    return tasks


def delete_task(tasks):
    try:
        task_id = int(input("Enter Task ID to delete: "))

        if task_id in tasks["Task_ID"].values:
            tasks = tasks[tasks["Task_ID"] != task_id].reset_index(drop=True)
            save_tasks(tasks)
            print("Task deleted successfully!")
        else:
            print("Task not found.")

    except ValueError:
        print("Invalid Task ID. Please enter a number.")

    return tasks


def update_task(tasks):
    try:
        task_id = int(input("Enter Task ID to update: "))

        if task_id in tasks["Task_ID"].values:
            new_name = input("Enter new task name: ").strip()

            if not new_name:
                raise ValueError("Task name cannot be empty!")

            tasks.loc[tasks["Task_ID"] == task_id, "Task_Name"] = new_name

            save_tasks(tasks)
            print("Task updated successfully!")
        else:
            print("Task not found.")

    except ValueError as error:
        print("Invalid input:", error)

    return tasks
