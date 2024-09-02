# TODO здесь писать код
import functools
from typing import Callable


users_with_permission = ['admin']


def check_permission(user: str) -> Callable:
    """
    Функция-декоратор с аргументом, для проверки доступа
    """
    def func_decorator(func: Callable) -> Callable:
        """
        Сама функция-декоратор для проверки доступа из списка разрешений пользователей
        """
        @functools.wraps(func)
        def wrapped_func(*args, **kwargs) -> None:
            """
            Обёртка с ошибкой PermissionError
            """
            try:
                if user in users_with_permission:
                    func(*args, **kwargs)
                else:
                    raise PermissionError('PermissionError: У пользователя '
                                          'недостаточно прав для выполнения {}'.
                                          format(func.__name__))
            except PermissionError as exc:
                print(exc)

        return wrapped_func
    return func_decorator


@check_permission('admin')
def delete_site():
    print('Удаляем сайт')


@check_permission('user_1')
def add_comment():
    print('Добавляем комментарий')


delete_site()
add_comment()

