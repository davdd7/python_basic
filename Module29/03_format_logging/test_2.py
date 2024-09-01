def what_say(argument):
    def decorator(func):
        def wrapped_func(*args, **kwargs):
            print('Что-то делает')
            func(argument)
            func(*args, **kwargs)
            print('Заканчивает делать')
            return func
        return wrapped_func
    return decorator


# @what_say('Здарова')
def say_hi(hi):
    print('Говорим {}'.format(hi))

