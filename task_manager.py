from storage import load_tasks, save_tasks

def add_task(task):
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)

def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

def delete_task(task_number):
    tasks = load_tasks()

    if 0 < task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        save_tasks(tasks)
        print(f"Deleted task: {removed}")
    else:
        print("Invalid task number.")