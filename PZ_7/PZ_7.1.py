# Вариант 10

def reverse_string(source: str) -> str:
    """Возвращает строку, символы которой расположены в обратном порядке."""
    return source[::-1]


def main() -> None:
    try:
        original = input("Введите строку: ")
        result = reverse_string(original)

        print("Исходная строка:     ", original)
        print("Результирующая строка:", result)
    except Exception as error:
        print("Произошла ошибка:", error)


if __name__ == "__main__":
    main()