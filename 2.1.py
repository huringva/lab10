import random

# 1. Создаем файл со случайными числами
with open("numbers.txt", "w", encoding="utf-8") as file:
    for _ in range(10):  # 10 случайных чисел
        file.write(str(random.randint(1, 100)) + "\n")

# 2. Читаем, считаем и записываем результат
numbers = []
with open("numbers.txt", "r", encoding="utf-8") as file:
    for line in file:
        numbers.append(float(line.strip()))

if numbers:
    total_sum = sum(numbers)
    average = total_sum / len(numbers)

    with open("result.txt", "w", encoding="utf-8") as file:
        file.write(f"Сумма: {total_sum}\n")
        file.write(f"Среднее арифметическое: {average}\n")
    print("Результат записан в result.txt")
else:
    print("Файл пуст.")