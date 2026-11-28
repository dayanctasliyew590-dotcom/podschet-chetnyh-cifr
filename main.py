"""Подсчёт количества чётных цифр в числе."""


def count_even_digits(number: int) -> int:
    """Возвращает количество чётных цифр (0, 2, 4, 6, 8) в целом числе."""
    digits = str(abs(number))
    return sum(int(digit) % 2 == 0 for digit in digits)


def format_result(even_count: int) -> str:
    """Формирует итоговое сообщение о количестве чётных цифр."""
    if even_count == 0:
        return "Чётных цифр нет!"
    return f"Чётных цифр: {even_count}"


def parse_number(raw_value: str) -> int:
    """Преобразует строку в целое число или вызывает ValueError при ошибке."""
    return int(raw_value.strip())


def main() -> None:
    """Точка входа в программу."""
    raw_value = input("Введите целое число: ")

    try:
        number = parse_number(raw_value)
    except ValueError:
        print("Ошибка: введите корректное целое число.")
        return

    even_count = count_even_digits(number)
    print(format_result(even_count))


if __name__ == "__main__":
    main()
