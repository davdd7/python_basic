# TODO здесь писать код
# Это создал просто проверить скорость работы при изменении места вызова контект-менеджера (по заданию)


import time


class LoggerDecorator:
    def __call__(self, func,  *args_1, **kwargs_1):
        def wrapped_func(*args, **kwargs):
            print('Вызов функции {}'.format(func.__name__))
            st = time.time()
            print('Аргументы: {args} {kwargs}'.format(args=args, kwargs=kwargs))
            res = func(*args, **kwargs)
            print('Результат: {}'.format(res))
            et = time.time()
            dt = et - st
            print('Время работы функции: {}'.format(dt))
            return res

        return wrapped_func


@LoggerDecorator()
def complex_algorithm(arg1, arg2):
    # Здесь выполняется сложный алгоритм
    res = 0
    with open('test.txt', 'w', encoding='utf8') as file:
        for i in range(arg1):
            for j in range(arg2):

                file.write(str(i + j))
                res += i + j
    return res


# Пример вызова функции с применением декоратора
result = complex_algorithm(10, 50)