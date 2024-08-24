# TODO здесь писать код
import functools
from typing import Callable, Any


CASH: dict[tuple, int] = dict()


def cashing(func: Callable) -> Any:
    """
    Декоратор функции. Вычисляет полученные
    значения чисел Фибоначчи и упрощает счёт в будущем (нет необходимости повторно их выгружать)
    """
    @functools.wraps(func)
    def wrapped_func(*args, **kwargs) -> int:
        if args[0] in CASH:
            return CASH[args[0]]
        else:
            result = func(*args, **kwargs)
            CASH[args[0]] = result
            return result
    return wrapped_func


@cashing
def fibonacci(number: int) -> int:
    """Функция для поиска числа Фибоначчи"""
    if number <= 1:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


# Вычисление числа Фибоначчи с использованием кеширования
print(fibonacci(300))  # Результат будет кеширован

# Повторное вычисление числа Фибоначчи с теми же аргументами
print(fibonacci(600))  # Результат будет взят из кеша

# Вычисление числа Фибоначчи с другим аргументом
print(fibonacci(1000))  # Результат будет вычислен и закеширован
