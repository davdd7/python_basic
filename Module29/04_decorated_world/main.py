# TODO здесь писать код

def decorator_with_args_for_any_decorator(func):
    def wrap(*args, **kwargs):
        print('Старт')
        res = func(*args, **kwargs)
        print('конец')
        return res
    return wrap()



@decorator_with_args_for_any_decorator
def decorated_decorator(func: Callable = , *args, **kwargs):
    def wrapped_decorator(*args, **kwargs):
        func(*args, **kwargs)
        return func
    return wrapped_decorator()



@decorated_decorator(100, 'рублей', 200, 'друзей')
def decorated_function(text: str, num: int) -> None:
    print("Привет", text, num)


decorated_function("Юзер", 101)


# Переданные арги и кварги в декоратор: (100, 'рублей', 200, 'друзей') {}
# Привет, Юзер 101