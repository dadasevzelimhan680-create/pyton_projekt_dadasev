def minmax(x, y):
    """Возвращает (min, max) из двух значений."""
    if x < y:
        return x, y
    return y, x


def get_float(prompt):
    """Запрашивает вещественное число с обработкой исключений."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Неправильно ввели! Введите число.")


def main():
    a = get_float("Введи число A: ")
    b = get_float("Введи число B: ")
    c = get_float("Введи число C: ")
    d = get_float("Введи число D: ")

    # Приводим пары к виду (min, max)
    a, b = minmax(a, b)   # в a — min(A,B), в b — max(A,B)
    c, d = minmax(c, d)   # в c — min(C,D), в d — max(C,D)
    a, c = minmax(a, c)   # в a — min всех, в c — промежуточный min
    b, d = minmax(b, d)   # в b — промежуточный max, в d — max всех

    minimum = a
    maximum = d

    print("Минимальное значение:", minimum)
    print("Максимальное значение:", maximum)


if __name__ == "__main__":
    main()