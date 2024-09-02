class Decorator:
    def __call__(self, func,  *args_1, **kwargs_1):
        def wrapped_func(*args, **kwargs):

            print('Выполняется что-то')
            res = func(*args, **kwargs)
            print('Выполняется что-то')
            return res
        return wrapped_func




@Decorator()
def some_func(x):
    print(x ** 2)
    print('Выполняется функция')


some_func(2)
