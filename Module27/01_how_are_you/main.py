# TODO здесь писать код
from typing import Callable, Any
import functools


def how_are_you(func: Callable) -> Any:
    """Декоратор функции. Спрашивает как дела перед запуском декорируемой функции"""
    @functools.wraps(func)
    def wrapped_func(*args, **kwargs) -> None:
        input('Как у тебя дела? ')
        print('А у меня как-то не очень... Ладно, держи свою функцию: ')
        func(*args, **kwargs)
    return wrapped_func


@how_are_you
def some_func() -> None:
    """Просто функция"""
    print('<Тут что-то происходит>')


some_func()
