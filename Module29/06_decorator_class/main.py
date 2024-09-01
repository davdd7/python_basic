# TODO здесь писать код
import time
from typing import Callable, Any
import functools


class LoggerDecorator:
    """
    Класс-декоратор для декорирования функции. Сбора её логов
    """
    def __call__(self, func: Callable,  *args_1, **kwargs_1) -> Callable:
        @functools.wraps(func)
        def wrapped_func(*args, **kwargs) -> Any:
            print('Вызов функции {}'.format(func.__name__))
            st = time.time()
            print('Аргументы: {args} {kwargs}'.format(args=args, kwargs=kwargs))
            res = func(*args, **kwargs)
            print('Результат: {}'.format(res))
            et = time.time()
            dt = et - st
            print('Время работы функции: {}'.format(dt))
            return res

        return wrapped_func


@LoggerDecorator()
def complex_algorithm(arg1, arg2):
    # Здесь выполняется сложный алгоритм
    res = 0
    for i in range(arg1):
        for j in range(arg2):
            with open('test.txt', 'w', encoding='utf8') as file:
                file.write(str(i + j))
                res += i + j
    return res


# Пример вызова функции с применением декоратора
result = complex_algorithm(10, 50)
