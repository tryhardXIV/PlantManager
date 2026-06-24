import json
from datetime import datetime, timedelta

FILE_NAME = "plants.json"


def load_plants():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []


def save_plants(plants):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(plants, file, ensure_ascii=False, indent=4)


def add_plant():
    name = input("Назва рослини: ")

    while True:
        date = input("Дата останнього поливу (РРРР-ММ-ДД): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Неправильний формат дати")

    while True:
        try:
            frequency = int(input("Частота поливу (днів): "))
            break
        except ValueError:
            print("Введіть число")

    plants = load_plants()

    plants.append({
        "name": name,
        "last_watering": date,
        "frequency": frequency
    })

    save_plants(plants)

    print("Рослину додано")


def show_plants():
    plants = load_plants()

    if not plants:
        print("Список порожній")
        return

    for i, plant in enumerate(plants, start=1):
        print(
            f"{i}. {plant['name']} | "
            f"Останній полив: {plant['last_watering']} | "
            f"Кожні {plant['frequency']} днів"
        )


def delete_plant():
    plants = load_plants()

    if not plants:
        print("Список порожній")
        return

    show_plants()

    try:
        index = int(input("Номер рослини для видалення: ")) - 1

        if 0 <= index < len(plants):
            deleted = plants.pop(index)
            save_plants(plants)
            print(f"{deleted['name']} видалено")
        else:
            print("Невірний номер")

    except ValueError:
        print("Введіть число")


def plants_for_today():
    plants = load_plants()

    today = datetime.now().date()

    found = False

    for plant in plants:
        last_watering = datetime.strptime(
            plant["last_watering"],
            "%Y-%m-%d"
        ).date()

        next_watering = last_watering + timedelta(
            days=plant["frequency"]
        )

        if next_watering <= today:
            print(plant["name"])
            found = True

    if not found:
        print("Сьогодні нічого поливати не потрібно")


def menu():
    while True:
        print("\n--- ОБЛІК РОСЛИН ---")
        print("1. Додати рослину")
        print("2. Показати всі рослини")
        print("3. Видалити рослину")
        print("4. Показати рослини для поливу сьогодні")
        print("5. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            add_plant()

        elif choice == "2":
            show_plants()

        elif choice == "3":
            delete_plant()

        elif choice == "4":
            plants_for_today()

        elif choice == "5":
            print("До побачення")
            break

        else:
            print("Невірний вибір")


menu()