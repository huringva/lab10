def analyze_shopping_list(filename: str) -> dict:
    total_cost = 0.0
    expensive_items = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    # Ожидаем формат: Название,Цена
                    parts = line.strip().split(',')
                    if len(parts) != 2:
                        raise ValueError("Неверный формат строки")

                    item_name = parts[0].strip()
                    price = float(parts[1].strip())

                    total_cost += price

                    if price > 1000:
                        expensive_items.append(f"{item_name} ({price} руб.)")

                except ValueError as e:
                    print(f"Пропущена некорректная строка: {line.strip()} ({e})")
    except FileNotFoundError:
        return {"error": "Файл не найден"}

    return {
        "total_cost": total_cost,
        "expensive_items": expensive_items
    }
print(analyze_shopping_list("shopping.txt"))