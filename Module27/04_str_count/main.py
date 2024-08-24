# TODO здесь писать код
from typing import Callable, Any
import functools


COUNT = [0]


def counter(func: Callable) -> Any:
    """Декоратор функции. Считает количество вызовов всех функций"""
    @functools.wraps(func)
    def wrapped_func(*args, **kwargs) -> None:
        COUNT[0] += 1
        print('Начало декорации')
        func(*args, **kwargs)
        print('Конец декорации')
        print('Всего вызовов: ', COUNT[0])

    return wrapped_func


@counter
def some_func() -> None:
    """Тестова функция"""
    print('Запуск 1')


@counter
def some_func_1() -> None:
    """Тестова функция"""
    print('Запуск 2')


@counter
def some_func_2() -> None:
    """Тестова функция"""
    print('Запуск 3')


some_func()
some_func_1()
some_func_2()
some_func()
