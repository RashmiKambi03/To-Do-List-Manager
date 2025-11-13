# ✅ To-Do List Manager
# --------------------------
# This program allows the user to add, view, and remove tasks from a simple list.

# Step 1: Create an empty list to store tasks
tasks = []

# Step 2: Create a menu-driven program
while True:
    print("\n TO-DO LIST MANAGER")
    print("1. Add a Task")
    print("2. View All Tasks")
    print("3. Remove a Task")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        # Add a new task
        task = input("Enter the new task: ")
        tasks.append(task)
        print(f" '{task}' added successfully!")

    elif choice == "2":
        # View all tasks
        if not tasks:
            print(" No tasks yet. Add some!")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")

    elif choice == "3":
        # Remove a task
        if not tasks:
            print(" No tasks to remove!")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
            try:
                task_num = int(input("Enter the task number to remove: "))
                removed = tasks.pop(task_num - 1)
                print(f" '{removed}' removed successfully!")
            except (ValueError, IndexError):
                print(" Invalid input! Please try again.")

    elif choice == "4":
        print(" Exiting To-Do List Manager. Have a productive day!")
        break

    else:
        print(" Invalid choice! Please enter 1–4.")
