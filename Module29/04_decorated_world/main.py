# TODO здесь писать код
from typing import Callable, Any
import functools

# Задание №3 меня капитально вымотало, поэтому тут я не так долго сидел) Всего пару тестовых документов создал))
# Я по большей части это задание в вебинаре подсмотрел :с
# с 31 по 38 строку написал здесь для понимания, потом чуток почудил ещё,
# затем видео посмотрел и можно сказать оттуда переписал
# В видео не объяснили, как он на func (строка 13) потом переключается.
# Если сможете объяснить - буду Вам очень признателен)


def decorator_with_args_for_any_decorator(func_2: Callable) -> Callable:
    """
    Декоратор, который может принять функцию-декоратор. Она же func_2
    """

    # Я надеюсь, что я правильно понял работу функции,
    # и в нужном месте установил functools.wraps

    @functools.wraps(func_2)
    def wrapped_args(*args, **kwargs) -> Callable:
        """
        Получает все аргументы, которые передаются из func_2
        Они же func: Callable, *args_1, **kwargs_1

        """
        def wrapped_func(func: Callable) -> Any:
            """
            Эта функция возвращает результат отработанной функции, где на первом месте стоит func
            при помощи чего она и разделяет аргументы
            """
            res = func_2(func, *args, **kwargs)
            return res

        return wrapped_func

    return wrapped_args


@decorator_with_args_for_any_decorator
def decorated_decorator(func: Callable, *args_1, **kwargs_1) -> Callable:   # отсюда уже сами!
    """
    Декоратор функции, в который передаются аргументы при декорировании
    """
    def wrapped_func(*args, **kwargs) -> Callable:
        """
        Декорирование
        """
        print('Список аргументов: {arg} {kw}'.format(arg=args_1, kw=kwargs_1))
        return func(*args, **kwargs)
    return wrapped_func

# Формат для тестирования. Делал для себя, чтобы разобраться

# def decorated_decorator(*args_1, **kwargs_1):   # отсюда уже сами!
#     print(*args_1, **kwargs_1)
#
#     def new_decorator(func):
#         def wrapped_func(*args, **kwargs):
#             func(*args, **kwargs)
#         return wrapped_func
#     return new_decorator


@decorated_decorator(100, 'рублей', 200, 'друзей')
def decorated_function(text: str, num: int) -> None:
    print("Привет", text, num)


decorated_function("Юзер", 101)

# Короче говоря эти два задания конкретно дали жару моей голове)))
