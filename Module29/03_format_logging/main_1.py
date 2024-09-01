# TODO здесь писать код

# Здесь скорректировал вызов функции для декорирования (на примере из вебинара)
# Тоже выдаёт ошибку, если указать @classmethod и поставить cls
#

import functools
from datetime import datetime
import time
from typing import Callable, Any


def change_time_format(some_str: str, date_obj: Any) -> str:
    """
    Меняет формат вывода даты

    Params:
        some_str: str
            необходимый форматы вывода данных
        date_obj: Any
            Сгенерированный объект модуля datetime
    """
    month_dict = {1: 'January', 2: 'February', 3: 'March', 4: 'April',
                  5: 'May', 6: 'June', 7: 'Jul',
                  8: 'August', 9: 'September', 10: 'October',
                  11: 'November', 12: 'December'}

    new_datetime_str = []

    year = date_obj.year
    month = date_obj.month
    day = date_obj.day
    hour = date_obj.hour
    minute = date_obj.minute
    second = date_obj.second
    microsecond = date_obj.microsecond

    for i_elem in some_str:
        if i_elem.lower() == 'y':
            new_datetime_str.append(str(year))
        elif i_elem.lower() == 'b':
            month_name = month_dict[month]
            new_datetime_str.append(month_name)
        elif i_elem.lower() == 'd':
            new_datetime_str.append(str(day))
        elif i_elem.lower() == 'h':
            new_datetime_str.append(str(hour))
        elif i_elem.lower() == 'm':
            new_datetime_str.append(str(minute))
        elif i_elem.lower() == 's':
            new_datetime_str.append(str(second))
        elif i_elem.lower() == 'ms':
            new_datetime_str.append(str(microsecond))
        else:
            new_datetime_str.append(str(i_elem))
    return ''.join(new_datetime_str)


def method_decorator(cls_name: str, time_format: str) -> Callable:      # Это добавил
    """
    Функция для декорирования методов (например класса)
    Фиксирует время запуска и время работы. Выдаёт эту информацию

    Params:
        method: Callable
            Передаваемая функция для декорирования
        cls_name: str
            Название класса для создания логирования
        time_format: str
            Строка для задавания формата выдачи даты. Вносится при декорировании класса
    """
    def wrape_the_method(method: Callable) -> Callable:

        @functools.wraps(method)
        def wrapped_method(*args, **kwargs):
            """
            Обёртка для декорирования
            """
            str_method = "'" + str(cls_name) + '.' + str(method.__name__) + "'"
            str_time = change_time_format(time_format, datetime.now())
            print('- Запускается {}. Дата и время запуска: {}'.
                  format(str_method, str_time))
            st = time.time()
            # print('Тут метод', end=' ')
            res = method(*args, **kwargs)
            et = time.time()
            dt = et - st
            print('- Завершение {}. Время работы {} s'.
                  format(str_method, round(dt, 3)))
            return res

        return wrapped_method
    return wrape_the_method


def log_methods(time_format: str) -> Callable:

    def wrapped_dec(cls):
        for i_method in dir(cls):
            if i_method.startswith('__') is False:
                cur_mt = getattr(cls, i_method)
                decorated_mt = method_decorator(cls.__name__, time_format)(cur_mt)      # Это изменил
                setattr(cls, i_method, decorated_mt)

        return cls
    return wrapped_dec


@log_methods('b d Y - H:M:S')
class A:

    def test_sum_1(self) -> int:
        print('test sum 1')
        number = 100
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result

# ("m d Y - H:M:S")


@log_methods("b d Y - H:M:S")
class B(A):

    def test_sum_1(self) -> Any:
        super().test_sum_1()
        print("Наследник test sum 1")

    @staticmethod
    def test_sum_2(self) -> int:    # Тут у меня засада какая-то. Он постоянно выдавал ошибку. Только static помог
        # Почему так? Помогите, плиз... Типа я передаю 2 аргумента

        print("test sum 2")

        number = 200
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result


my_obj = B()
my_obj.test_sum_1()
my_obj.test_sum_2()

# Мне кажется, что нужно просто принять, что pycharm выдаёт ошибку. Тогда и спать начну
