# TODO здесь писать код
import functools
from typing import Callable, Any


app: dict[str, Callable] = dict()


def callback(some_route: str) -> Callable:
    """
    Функция для добавления аргументов в декоратор
    """
    def add_route(func: Callable) -> Callable:
        """
        Сам декоратор функции, в котором создаётся путь (маршрут) для функции
        """
        app[some_route] = func

        @functools.wraps(func)
        def wrapped_func(*args, **kwargs) -> Any:
            """
            Обёртка. Вызов функции и возврат результата
            """
            res = func(*args, **kwargs)
            return res
        return wrapped_func
    return add_route


@callback('//')
def example():
    print('Пример функции, которая возвращает ответ сервера')
    return 'OK'


route = app.get('//f')
if route:
    response = route()
    print('Ответ:', response)
else:
    print('Такого пути нет')
