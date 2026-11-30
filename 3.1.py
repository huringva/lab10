import csv

# Словарь для хранения сумм и количества оценок
students = {}

with open("grades_csv.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        if len(row) == 3:
            name, subject, grade = row[0], row[1], int(row[2])

            if name not in students:
                students[name] = {"sum": 0, "count": 0}

            students[name]["sum"] += grade
            students[name]["count"] += 1

print("Средний балл студентов:")
for name, data in students.items():
    avg = data["sum"] / data["count"]
    print(f"{name}: {avg:.2f}")