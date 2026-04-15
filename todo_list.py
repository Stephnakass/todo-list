tasks = []

# LOAD tasks from file at startup
try:
    with open("tasks.txt", "r") as file:
        for line in file:
            line = line.strip()
            if " | " in line:
                name, done = line.split(" | ")
                tasks.append({"name": name, "done": done == "True"})
except FileNotFoundError:
    pass


def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task["name"] + " | " + str(task["done"]) + "\n")


while True:
    # SUMMARY
    unfinished_count = 0
    completed_count = 0

    for task in tasks:
        if task["done"]:
            completed_count += 1
        else:
            unfinished_count += 1

    print("\n" + "=" * 35)
    print("📋  YOUR TO-DO LIST")
    print("=" * 35)
    print(f"🕒 Unfinished: {unfinished_count} | ✅ Completed: {completed_count}")
    print("-" * 35)

    print("\nChoose an option:")
    print("1️⃣  Add task")
    print("2️⃣  View unfinished tasks")
    print("3️⃣  View completed tasks")
    print("4️⃣  Mark task as completed")
    print("5️⃣  Mark task as unfinished")
    print("6️⃣  Quit")

    choice = input("\n👉 Your choice: ")

    if choice == "1":
        print("\n📝 Add a new task")
        task_name = input("Enter task: ")
        tasks.append({"name": task_name, "done": False})
        save_tasks()
        print("✨ Task added successfully!")

    elif choice == "2":
        print("\n🕒 Unfinished tasks:")
        unfinished_tasks = []

        for task in tasks:
            if not task["done"]:
                unfinished_tasks.append(task)

        if len(unfinished_tasks) == 0:
            print("🎉 Nothing here! You're all caught up!")
        else:
            for i, task in enumerate(unfinished_tasks, start=1):
                print(f"{i}. {task['name']}")

    elif choice == "3":
        print("\n✅ Completed tasks:")
        completed_tasks = []

        for task in tasks:
            if task["done"]:
                completed_tasks.append(task)

        if len(completed_tasks) == 0:
            print("😴 No completed tasks yet.")
        else:
            for i, task in enumerate(completed_tasks, start=1):
                print(f"{i}. {task['name']}")

    elif choice == "4":
        print("\n✔️ Mark a task as completed")
        unfinished_tasks = []

        for task in tasks:
            if not task["done"]:
                unfinished_tasks.append(task)

        if len(unfinished_tasks) == 0:
            print("🎉 Nothing to complete! You're amazing.")
        else:
            for i, task in enumerate(unfinished_tasks, start=1):
                print(f"{i}. {task['name']}")

            try:
                task_number = int(input("\nEnter task number: "))

                if 1 <= task_number <= len(unfinished_tasks):
                    selected_task = unfinished_tasks[task_number - 1]
                    selected_task["done"] = True
                    save_tasks()
                    print("🏆 Task completed! Nice work.")
                else:
                    print("⚠️ Invalid number.")
            except ValueError:
                print("⚠️ Please enter a valid number.")

    elif choice == "5":
        print("\n↩️ Mark a task as unfinished")
        completed_tasks = []

        for task in tasks:
            if task["done"]:
                completed_tasks.append(task)

        if len(completed_tasks) == 0:
            print("📭 No completed tasks to move back.")
        else:
            for i, task in enumerate(completed_tasks, start=1):
                print(f"{i}. {task['name']}")

            try:
                task_number = int(input("\nEnter task number: "))

                if 1 <= task_number <= len(completed_tasks):
                    selected_task = completed_tasks[task_number - 1]
                    selected_task["done"] = False
                    save_tasks()
                    print("🔄 Task moved back to unfinished.")
                else:
                    print("⚠️ Invalid number.")
            except ValueError:
                print("⚠️ Please enter a valid number.")

    elif choice == "6":
        print("\n👋 Goodbye! Stay productive.")
        break

    else:
        print("⚠️ Invalid choice. Try again.")