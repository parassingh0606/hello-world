with open("tasks.txt", "w") as file:
    file.write("buy groceries\n")
    file.write("do your homework\n")
    file.write("clean your room\n")

with open("tasks.txt", "r") as file:
    tasks = file.read()
    print(tasks)
