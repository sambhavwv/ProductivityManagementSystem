from task_manager import (
    load_tasks,
    add_task,
    view_tasks,
    search_task,
    mark_completed,
    delete_task,
    update_task
)


def main():

    tasks = load_tasks()

    while True:

        print("\n" + "=" * 45)
        print("       PRODUCTIVITY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Mark Task Completed")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            tasks = add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            tasks = update_task(tasks)

        elif choice == "4":
            tasks = delete_task(tasks)

        elif choice == "5":
            search_task(tasks)

        elif choice == "6":
            tasks = mark_completed(tasks)

        elif choice == "7":
            print("\nThank you for using Productivity Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
