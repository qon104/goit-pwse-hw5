import sys

def parse_args():
    """Парсинг аргументів командного рядка"""
    if len(sys.argv) < 2:
        print("Вкажіть кількість днів: py main.py <days> [currency1 currency2...]")
        sys.exit(1)

    try:
        days = int(sys.argv[1])
    except ValueError:
        print("Кількість днів має бути числом")
        sys.exit(1)

    if days < 1 or days > 10:
        print("Можна отримати курс максимум за останні 10 днів")
        sys.exit(1)

    currencies = ["EUR", "USD"]
    if len(sys.argv) > 2:
        currencies = [c.upper() for c in sys.argv[2:]]

    return days, currencies


