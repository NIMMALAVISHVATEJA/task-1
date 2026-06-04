tasks = []

while True:
    task = input("Enter a task: ")
    tasks.append(task)

    choice = input("Add another task? (yes/no): ")

    if choice.lower() != "yes":
        break

print("\nYour Tasks:")
for i, task in enumerate(tasks, start=1):
    print(f"{i}. {task}")