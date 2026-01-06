import datetime

tasks = []   

def add_task():
    desc = input("Task description: ")
    date_str = input("Deadline (YYYY-MM-DD): ")
    try:
        deadline = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        tasks.append((desc, deadline))
        print("Task added.")
    except ValueError:
        print("Invalid date format.")

def view_tasks():
    now = datetime.datetime.now()
    if not tasks:
        print("No tasks yet.")
        return
    print("\n=== Tasks ===")
    for i, (desc, deadline) in enumerate(tasks, 1):
        status = "OVERDUE!" if deadline < now else "pending"
        print(f"{i}. {desc}  —  due {deadline}  [{status}]")

while True:
    print("\nSimple Task Scheduler")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
