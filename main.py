"""Конвертер длины и массы."""
from math import isfinite

KM_PER_MILE = 1.609344

# Исходная единица, целевая единица и множитель.
UNITS = {
    "1": ("м", "см", 100),
    "2": ("см", "м", 0.01),
    "3": ("кг", "г", 1000),
    "4": ("г", "кг", 0.001),
    "5": ("км", "mi", 1 / KM_PER_MILE),
    "6": ("mi", "км", KM_PER_MILE),
}


def convert(choice, value):
    if choice not in UNITS:
        raise ValueError("Выберите пункт из меню.")
    if not isfinite(value) or value < 0:
        raise ValueError("Нужно конечное число не меньше нуля.")
    result = value * UNITS[choice][2]
    if not isfinite(result):
        raise ValueError("Слишком большое значение.")
    return result


def main():
    print("Конвертер длины и массы")
    for key, (source, target, _) in UNITS.items():
        print(f"{key}. {source} → {target}")
    print("0. Выход")

    while True:
        choice = input("Номер операции: ").strip()
        if choice == "0":
            break
        if choice not in UNITS:
            print("Выберите пункт из меню.")
            continue
        source, target, _ = UNITS[choice]
        raw = input(f"Введите значение в {source}: ")
        try:
            value = float(raw.replace(",", "."))
        except ValueError:
            print("Введите число.")
            continue
        try:
            result = convert(choice, value)
        except ValueError as error:
            print(error)
            continue
        print(f"{value:.12g} {source} = {result:.12g} {target}")


if __name__ == "__main__":
    main()
