tasks = []


def show_menu():
    while True:
        print("\n=== TO-DO LIST ===")
        print("1. Add task\n2. Remove task\n3. Mark task as done\n4. View tasks\n5. Exit")

        try:
            get_choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a number.")
            continue

        match get_choice:
            case 1:
                add_task()
            case 2:
                remove_task()
            case 3:
                mark_task()
            case 4:
                view_tasks()
            case 5:
                print("Visit again!")
                break
            case _:
                print("Choose a number between 1 and 5.")


def add_task():
    title = input("Enter title of your task: ").strip()
    if title == "":
        print("Task cannot be empty!")
        return
    tasks.append({"title": title, "done": False})
    print("Task added!")


def get_task_index():
    if not tasks:
        print("No tasks yet.")
        return None

    view_tasks()

    try:
        number = int(input("Enter task number: "))
    except ValueError:
        print("Please enter a number.")
        return None

    if number < 1 or number > len(tasks):
        print("Invalid task number.")
        return None

    return number - 1


def remove_task():
    index = get_task_index()
    if index is None:
        return
    removed = tasks.pop(index)
    print(f"Removed: {removed['title']}")


def mark_task():
    index = get_task_index()
    if index is None:
        return
    tasks[index]["done"] = True
    print("Task marked as done!")


def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


if __name__ == "__main__":
    show_menu()
