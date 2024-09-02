# TODO здесь писать код
from typing import Callable
import functools


def singleton(cls: Callable) -> Callable:
    """
    Декоратор класса

        Params:
            instances: dict
                Словарь для хранения объекта и ссылки на объект (сам класс)
    """
    instances: dict[Callable, Callable] = dict()

    @functools.wraps(cls)
    def wrap_dec(*args, **kwargs) -> Callable:
        """
        Возвращает класс, если он уже создан, или создаёт его
        """
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return wrap_dec


@singleton
class Example:

    # __instance = None

    # def __new__(cls, *args, **kwargs):
    #     if cls.__instance is None:
    #         cls.__instance = super().__new__(cls)
    #     return cls.__instance

    def __init__(self):

        pass


my_obj = Example()
my_another_obj = Example()

print(id(my_obj))
print(id(my_another_obj))

print(my_obj is my_another_obj)

