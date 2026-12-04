def sum_of_digits(number):
    """Возвращает сумму цифр числа."""
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def count_steps_to_zero(number):
    """Считает, за сколько действий число станет нулём."""
    steps = 0
    while number > 0:
        number -= sum_of_digits(number)
        steps += 1
    return steps


def get_positive_int(prompt):
    """Запрашивает целое положительное число с обработкой исключений."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Число должно быть положительным!")
                continue
            return value
        except ValueError:
            print("Неправильно ввели! Введите целое число.")


def main():
    number = get_positive_int("Введи целое положительное число: ")
    print("Через", count_steps_to_zero(number), "действий(я) получится нуль.")


if __name__ == "__main__":
    main()