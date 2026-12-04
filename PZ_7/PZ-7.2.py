# Вариант 10

def get_last_directory(full_path: str) -> str:
    """
    Возвращает название последнего каталога в пути к файлу.
    Если файл лежит в корневом каталоге, возвращает '\\'.
    """
    # Отделяем имя файла от пути (всё, что до последнего '\')
    path_part = full_path.rsplit("\\", 1)[0]

    # Файл в корневом каталоге: путь вида "C:" или "C:\"
    if path_part.endswith(":") or path_part.endswith(":\\") or path_part == "":
        return "\\"

    # Название последнего каталога — часть после предпоследнего '\'
    last_dir = path_part.rsplit("\\", 1)[-1]

    # Если после разделения получилась пустая строка — корень
    return last_dir if last_dir else "\\"


def main() -> None:
    try:
        full_path = input(r"Введите полное имя файла (например, C:\Folder\Sub\file.txt): ")
        result = get_last_directory(full_path)

        print("Полное имя файла:        ", full_path)
        print("Название последнего каталога:", result)
    except Exception as error:
        print("Произошла ошибка:", error)


if __name__ == "__main__":
    main()