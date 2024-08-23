# TODO здесь писать код
from typing import Callable, Any
import time
import functools


def timer(func: Callable) -> Any:
    """Декоратор, который замедляет функцию на несколько секунд"""

    @functools.wraps(func)
    def wrapped_func(*args, **kwargs) -> None:
        # time.sleep(3) - Так же можно использовать
        st = time.time()
        dt = 0
        while dt < 3:
            dt = 0
            et = time.time()
            dt = et - st
        func(*args, **kwargs)

    return wrapped_func


# Изучил информацию в интернете и нашёл такой способ. Он крутой
def delay(sec: int) -> Any:
    """Декоратор, который задает задержку. Внутри него другой возвращаемый декоратор"""
    def decorator(func: Callable) -> Any:
        """Основной декоратор, который задаёт обёртку для функции"""
        @functools.wraps(func)
        def wrap_function(*args, **kwargs) -> None:
            time.sleep(sec)
            func(*args, **kwargs)
        return wrap_function
    return decorator


@timer
def some_func() -> None:
    """Тестовая функция 1"""
    print('<происходит что-нибудь>')


@delay(5)
def some_func_2() -> None:
    """Тестовая функция 2"""
    print('<происходит что-нибудь2>')


print('Программа запустилась', time.time())
some_func()
print('Программа закончилась', time.time())

print()

print('Программа запустилась2', time.time())
some_func_2()
print('Программа закончилась2', time.time())
