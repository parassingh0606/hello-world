tasks = []
print("welcome to do list app")

while True:
    task = input("add task write exit to exit")
    if task.lower() == "exit":
        break
    else:
        tasks.append(task)
        print("added")

print("your tasks are")
for t in tasks:
    print(f"tasks are : {t}")
