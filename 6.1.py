def load_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


tasks = load_tasks()

while True:
    print("\n--- Список задач ---")
    if not tasks:
        print("Задач нет.")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

    print("\n1. Добавить задачу\n2. Отметить выполненной\n3. Выход")
    choice = input("Выберите действие: ")

    if choice == "1":
        new_task = input("Введите задачу: ")
        tasks.append(f"[ ] {new_task}")
        save_tasks(tasks)
    elif choice == "2":
        try:
            num = int(input("Номер задачи: ")) - 1
            tasks[num] = tasks[num].replace("[ ]", "[X]")
            save_tasks(tasks)
        except (ValueError, IndexError):
            print("Неверный номер задачи.")
    elif choice == "3":
        break