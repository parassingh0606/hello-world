def show_menu():
    print("1. show task")
    print("2. add task")
    print("3. to exit")
    print("4. delete task")


def view_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            if tasks:
                for task in tasks:
                    print("- " + task.strip())

            else:
                print("no tasks fouded")

    except FileNotFoundError:
        print("no file founded yet")


def add_task():
    task = input("enter your new task")
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
        print("task added")


def delete_task():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("no tasks to delete")
            return

        for i, task in enumerate(tasks, start=1):
            print(f"{i}, {task.strip()}")

        task_number = int(input("Enter number of task to delete a task : "))

        if 1 <= task_number <= len(tasks):
            deleted = tasks.pop(task_number - 1)
            with open("tasks.txt", "w") as file:
                print(f"deleted : {deleted.strip}")

        else:
            print(" invalid number")

    except FileNotFoundError:
        print(" No File Founded")

    except ValueError:
        print(" invalid number(please enter a right number)")


while True:

    show_menu()
    choice = input("enter a number from 1 to 4")

    if choice == "1":
        view_tasks()

    elif choice == "2":
        add_task()

    elif choice == "3":
        print("thank u")
        break
    elif choice == "4":
        delete_task()

    else:
        print("invalid number")
