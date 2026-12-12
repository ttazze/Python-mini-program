import json
import os

file_path = "tasks.json"

def load_tasks():
    #Create or open a json.
    if not os.path.exists(file_path):
        with open(file_path,"w",encoding="utf-8") as f:
            json.dump([],f)
        return []
    try:
        with open(file_path,"r",encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
            with open(file_path,"w",encoding="utf-8") as f:
                json.dump([],f)
            return []

def show_tasks():
    #Display all tasks.
    print("\n====== My To-do List ======")
    if not tasks:
        print("No tasks yet!")
    else:
        for index, task in enumerate(tasks, start=1):
            status = "✓" if task["completed"] else " "
            print(f"{index}. [{status}] {task['name']} {task['deadline']}")
    print("===========================\n")

def add_task():
    #Add a new task.
    name = input("Enter a new task: ").strip()
    deadline = input("Enter the deadline: ").strip()
    if name:
        tasks.append({
            "name": name,
            "completed": False,
            "deadline":deadline
        })
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")

def complete_task():
    #Mark a task as completed.
    show_tasks()
    if not tasks:
        return
    try:
        number = int(input("Enter task number to complete: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")

def delete_task():
    #Delete a task.
    show_tasks()
    if not tasks:
        return
    try:
        number = int(input("Enter task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Deleted: {removed['name']}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")

def main():
    #Main program.
    while True:
        print("\n===== TO-DO LIST APP =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")
        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye! Have a productive day!")
            with open("tasks.json","w",encoding="utf-8") as f:
                json.dump(tasks,f,ensure_ascii=False,indent=2)
            break
        else:
            print("Invalid choice. Please try again!")

if __name__ == "__main__":
    tasks = load_tasks()
    main()
