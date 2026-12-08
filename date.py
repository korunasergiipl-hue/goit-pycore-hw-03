from datetime import datetime


def get_days_from_today(date: str) -> int:
    """
    Розраховує кількість днів між заданою датою і поточною датою.

    :param date: Рядок з датою у форматі 'РРРР-ММ-ДД' (наприклад, '2020-10-09')
    :return: Ціле число днів (якщо дата в майбутньому — повертає від'ємне число)
    """
    try:
        # Перетворюємо рядок у об'єкт date (ігноруючи час)
        target_date = datetime.strptime(date, "%Y-%m-%d").date()

        # Отримуємо поточну дату без урахування часу
        today_date = datetime.today().date()

        # Обчислюємо різницю між поточною датою та заданою
        delta = today_date - target_date

        return delta.days

    except ValueError:
        # Обробка винятку, якщо передано рядок у невірному форматі
        print(f"Помилка: дата '{date}' має бути у форматі 'YYYY-MM-DD'.")
        return None


# --- Блок для перевірки роботи функції ---
if __name__ == "__main__":
    # Приклад 1: дата в минулому
    print(get_days_from_today("2020-10-09"))

    # Приклад 2: дата в майбутньому (поверне від'ємне значення)
    print(get_days_from_today("2028-10-09"))

    # Приклад 3: некоректний формат (перевірка try-except)
    print(get_days_from_today("09.10.2020"))