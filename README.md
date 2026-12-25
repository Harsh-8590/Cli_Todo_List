# CLI To-Do List

A command-line to-do list application built with Python. Add tasks, mark them as done, remove them, and view your list, all from the terminal.

## What does it look like?

Here is a sample session showing how the program works. Text after the prompt (like the `1` in `Enter your choice: 1`) is what the user types.

(The menu is shown before every choice. It is shortened below after the first time.)

**1. Adding tasks**

```
=== TO-DO LIST ===
1. Add task
2. Remove task
3. Mark task as done
4. View tasks
5. Exit
Enter your choice: 1
Enter title of your task: Buy milk
Task added!

Enter your choice: 1
Enter title of your task: Finish homework
Task added!
```

**2. Viewing tasks**

```
Enter your choice: 4

Your tasks:
1. [ ] Buy milk
2. [ ] Finish homework
```

`[ ]` means the task is pending.

**3. Marking a task as done**

```
Enter your choice: 3

Your tasks:
1. [ ] Buy milk
2. [ ] Finish homework
Enter task number: 2
Task marked as done!
```

After this, viewing the list shows:

```
Your tasks:
1. [ ] Buy milk
2. [x] Finish homework
```

`[x]` means the task is completed.

**4. Removing a task**

```
Enter your choice: 2

Your tasks:
1. [ ] Buy milk
2. [x] Finish homework
Enter task number: 1
Removed: Buy milk
```

**5. Handling mistakes**

The program does not crash on wrong input:

```
Enter your choice: abc
Please enter a number.

Enter your choice: 9
Choose a number between 1 and 5.

Enter task number: 99
Invalid task number.

Enter title of your task:
Task cannot be empty!
```

**6. Exiting**

```
Enter your choice: 5
Visit again!
```

## Features

- Add new tasks
- View all tasks with numbering and status (`[ ]` pending, `[x]` done)
- Mark a task as done
- Remove a task by its number
- Input validation for blank titles, letters instead of numbers, and out-of-range numbers
- Friendly messages when the list is empty

## Requirements

- Python 3.10 or higher (the program uses the `match` statement)
- No external libraries needed

Check your version:

```bash
python --version
```

## How to Run

1. Download the project: click the green **Code** button, then **Download ZIP**, and extract it.
2. Open a terminal in the extracted folder.
3. Run:

```bash
python todo.py
```

4. Type the number of the option you want and press Enter.

## How It Works

Each task is stored as a dictionary inside a list:

```python
tasks = [
    {"title": "Buy milk", "done": False},
    {"title": "Finish homework", "done": True},
]
```

| Function | Purpose |
|---|---|
| `show_menu()` | Runs the main loop and handles menu choices |
| `add_task()` | Asks for a title and adds a new task |
| `view_tasks()` | Prints all tasks with numbers and status |
| `get_task_index()` | Shows tasks, asks for a number, and validates it |
| `remove_task()` | Deletes the chosen task |
| `mark_task()` | Marks the chosen task as done |

## Concepts Practiced

- Lists and dictionaries (a list of dictionaries)
- Functions and code reuse
- `while` loops and `match` statements
- `enumerate()` for numbering
- Exception handling with `try/except`
- Input validation

## Limitations

Tasks are stored in memory only, so they are lost when the program closes.

## Future Improvements

- [ ] Save and load tasks using a JSON file
- [ ] Edit an existing task
- [ ] Add priorities (high, medium, low)
- [ ] Add due dates
- [ ] Write unit tests with `pytest`

## Author

**Harsh Kuhikar**

GitHub: [@Harsh-8590](https://github.com/Harsh-8590)

Repository: [CLI To-Do List](https://github.com/Harsh-8590/Cli_Todo_List)
