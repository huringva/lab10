with open("app1.log", "r", encoding="utf-8") as file_in, \
        open("errors_only.log", "w", encoding="utf-8") as file_out:
    for line in file_in:
        if "ERROR" in line:
            file_out.write(line)

print("Отфильтрованные ошибки записаны в errors_only.log")