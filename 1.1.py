# Запрос текста и сохранение
while True:
    note = input("Введите заметку (или 'exit' для выхода): ")
    if note.lower() == 'exit':
        break
    with open("notes.txt", "a", encoding="utf-8") as file:
        file.write(note + "\n")

# Чтение и вывод
print("\n--- Ваши записи ---")
try:
    with open("notes.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("Файл пока пуст.")