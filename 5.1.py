# Инициализируем словарь счетчиков
counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}

with open("app.log", "r", encoding="utf-8") as file:
    for line in file:
        for level in counts.keys():
            if level in line:
                counts[level] += 1

# Вывод в консоль
print("Статистика логов:")
for level, count in counts.items():
    print(f"{level}: {count}")

# Запись в файл
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("Статистика логов:\n")
    for level, count in counts.items():
        file.write(f"{level}: {count}\n")