def safe_read(filename: str) -> list:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
        return []
    except PermissionError:
        print(f"Ошибка: Нет прав на чтение файла '{filename}'.")
        return []
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")
        return []

# Тест (файла no_such_file.txt не существует)
result = safe_read("no_such_file.txt")
print(f"Результат выполнения: {result}")