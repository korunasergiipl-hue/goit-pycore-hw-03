import random


def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    """
    Генерує набір унікальних відсортованих випадкових чисел для лотереї.

    :param min: Мінімальне можливе число (не менше 1)
    :param max: Максимальне можливе число (не більше 1000)
    :param quantity: Кількість чисел для вибору
    :return: Відсортований список унікальних чисел або порожній список [], якщо параметри некоректні
    """
    # 1. Перевірка валідності вхідних параметрів
    if min < 1 or max > 1000 or min > max:
        return []

    # Кількість можливих унікальних чисел у діапазоні
    range_count = max - min + 1

    # Перевіряємо, чи кількість запитуваних чисел є адекватною
    if quantity < 1 or quantity > range_count:
        return []

    # 2. Генерація унікальних випадкових чисел у заданому діапазоні
    # range(min, max + 1) включає верхню межу max
    numbers = random.sample(range(min, max + 1), quantity)

    # 3. Повертаємо відсортований список
    return sorted(numbers)


# --- Блок для перевірки роботи функції ---
if __name__ == "__main__":
    # Коректний виклик
    lottery_numbers = get_numbers_ticket(1, 49, 6)
    print("Ваші лотерейні числа:", lottery_numbers)

    # Перевірка валідації (повернуть порожній список [])
    print("Некоректний min:", get_numbers_ticket(0, 49, 6))
    print("Некоректний max:", get_numbers_ticket(1, 1005, 6))
    print("Занадто велика quantity:", get_numbers_ticket(1, 10, 15))