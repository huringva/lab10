import csv

filename = "grades_csv.csv"

data = [
    ["Иванов", "Математика", 4],
    ["Иванов", "Физика", 5],
    ["Петров", "Математика", 3],
    ["Петров", "Физика", 4]
]

with open(filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print(f"Файл {filename} успешно создан!")
