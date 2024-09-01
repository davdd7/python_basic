def some_decorator(func):
    def wrap(*args, **kwargs):
        print('начало декорирования 1')
        res = func(*args, **kwargs)
        print('конец декорирования 1')
        return res
    return wrap


# @some_decorator
# def add_arguments(*args_1, **kwargs_2):
@some_decorator
def some_decorator_2(new_func):
    def wrap(*args, **kwargs):
        print('начало декорирования 2')

        new_func(*args, **kwargs)

        print('конец декорирования 2')
    return wrap()


@some_decorator_2
def some_func(elem):
    print(elem ** 2)



some_func(2)
