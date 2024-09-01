import functools
from datetime import datetime
import time
from typing import Callable, Any


def change_time_format(some_str: str, date_obj: Any) -> str:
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


def method_decorator(method: Callable) -> Callable:
    @functools.wraps(method)
    def wrapped_method(*args, **kwargs):
        st = time.time()
        res = method(*args, **kwargs)  # Передаем аргументы функции
        et = time.time()

        dt = et - st
        print(f'Время работы {round(dt, 3)} с')
        return res

    return wrapped_method


def log_methods(time_format: str, *, decorator: Callable =method_decorator):
    @functools.wraps(decorator)
    def wrapped_dec(cls):
        for i_method in dir(cls):
            if not i_method.startswith('__'):
                cur_mt = getattr(cls, i_method)
                if callable(cur_mt):  # Проверяем, является ли это методом
                    str_method = f"'{cls.__name__}.{i_method}'"
                    str_time = change_time_format(time_format, datetime.now())
                    print(f'- Запускается {str_method}. Дата и время запуска: {str_time}')

                    decorated_mt = decorator(cur_mt)
                    setattr(cls, i_method, decorated_mt)

                    print(f'- Завершение {str_method}.')

        return cls

    return wrapped_dec


@log_methods('b d Y - H:M:S')
class A:

    def test_sum_1(self) -> int:
        print('test sum 1')
        number = 100
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])  # Исправляем на '**'

        return result


@log_methods("b d Y - H:M:S")
class B(A):

    def test_sum_1(self):
        super().test_sum_1()
        print("Наследник test sum 1")

    @classmethod
    def test_sum_2(cls) -> int:
        print("test sum 2")
        number = 200
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result


# Создаем объект и тестируем методы
my_obj = B()
my_obj.test_sum_1()
my_obj.test_sum_2()
