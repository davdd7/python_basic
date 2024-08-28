# TODO здесь писать код
import os
from typing import Any


class File:
    """
    Класс контекст-менеджера для работы с файлами

    Attributes:
        path_to_file:
            Путь к файлу
        mode:
            Режим, в котором открывается файл
        some_file:
            Файл
    """
    def __init__(self, path_to_file: str, mode: str = 'r') -> None:
        """
        Инициализатор класса
        """
        self.path_to_file = path_to_file
        self.mode = mode
        self.some_file = None

    def __enter__(self) -> Any:
        """
        Вход контекст-менеджера при выполнении кода with. Осуществляет проверку на наличие файла.
        Если файла не существует - создаёт его
        """
        try:
            self.some_file = open(self.path_to_file, self.mode, encoding='utf-8')
            return self.some_file
        except FileNotFoundError:
            print('{file_name} такого файла не существует. '
                  'Файл будет создан и открыт в режиме записи'.
                  format(file_name=self.path_to_file))
            self.some_file = open(self.path_to_file, 'w', encoding='utf-8')

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> bool:
        """
        После выполнения блока кода финализирует (закрывает) файл и отлавливает ошибки
        """
        self.some_file.close()
        return True


new_path = 'some_file.txt'

new_file = File(os.path.join(new_path))

with new_file as some_file:
    if os.path.getsize(new_path) == 0:
        print('Файл пустой')
    else:
        for i_line in some_file:
            print(i_line)
