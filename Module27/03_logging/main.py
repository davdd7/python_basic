# TODO здесь писать код
from typing import Callable, Any
import functools
import os
import datetime
import time


def logging(func: Callable) -> Any:
    """Декоратор для логирования функции"""
    @functools.wraps(func)
    def wrapped_func(*args, **kwargs) -> None:
        time.sleep(0.2)
        try:

            print('NAME: {name}\nDOC: {doc}'.format(
                name=func.__name__, doc=func.__doc__))
            func(*args, **kwargs)
            print()
        except Exception as exc:
            with open(os.path.join('function_errors.log'), 'a', encoding='utf-8') as file:
                file.write('ERROR! FUNCTION NAME: ' + str(func.__name__) + ' ERROR TIME: '
                           + str(datetime.datetime.now()) + '\n')
                file.write(str(type(exc)) + ' ' + str(exc) + '\n' + '\n')

    return wrapped_func


@logging
def some_func(name):
    """Функция, которая говорит привет"""
    print('привет! {}'.format(name))


@logging
def some_crashed_func(number):
    """Это сломанная функция"""
    print('Привет!' + number)


@logging
def some_func_2():
    """Финальная функция"""
    print('Вот и закончилась программа!')


some_func('Dima')
some_crashed_func(12)
some_func_2()
