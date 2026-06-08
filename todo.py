# To-Do List Application

# A list to store tasks
tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks in your To-Do list.\n")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✔" if task['completed'] else "✘"
            print(f"{i}. [{status}] {task['name']}")
        print()

def add_task():
    task_name = input("Enter the task: ").strip()
    if task_name:
        tasks.append({"name": task_name, "completed": False})
        print(f"Task '{task_name}' added!\n")
    else:
        print("Task cannot be empty!\n")

def mark_completed():
    show_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the task number to mark as completed: "))
            if 1 <= task_num <= len(tasks):
                tasks[task_num - 1]['completed'] = True
                print(f"Task '{tasks[task_num - 1]['name']}' marked as completed!\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid number.\n")

def delete_task():
    show_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the task number to delete: "))
            if 1 <= task_num <= len(tasks):
                removed_task = tasks.pop(task_num - 1)
                print(f"Task '{removed_task['name']}' deleted!\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid number.\n")

def main():
    while True:
        print("==== To-Do List Menu ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        print()
        
        if choice == '1':
            show_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            mark_completed()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Goodbye! Have a productive day! ✅")
            break
        else:
            print("Invalid choice! Please enter 1-5.\n")

# Run the program
if __name__ == "__main__":
    main()