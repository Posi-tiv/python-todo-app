def add_task(task):
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    print(f"Task '{task}' added.")

def delete_task(task_number, tasks):
    removed_task = tasks.pop(task_number - 1)

    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

    print(f"Task '{removed_task}' removed.")

try:
    with open("tasks.txt", "r") as file:
        tasks = [line.strip() for line in file if line.strip()]  
except FileNotFoundError:
    tasks = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    try:
        choice = int(input("Choose an option (1-4): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if choice == 1:
        new_task = input("Enter a new task: ").strip()
        if new_task:
            add_task(new_task)
            tasks.append(new_task)
        else:
            print("Task cannot be empty.")
    elif choice == 2:
        if not tasks:
            print("No tasks found.")
        else:
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")
    elif choice == 3:
        if not tasks:
            print("No tasks to remove.")
        else:
            try:
                task_number = int(input("Enter the number of the task to remove: "))
                if 1 <= task_number <= len(tasks):
                    delete_task(task_number, tasks)
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
    elif choice == 4:
        print("Exiting the to-do list application.")
        break
    else:
        print("Invalid choice. Please choose a number between 1 and 4.")
