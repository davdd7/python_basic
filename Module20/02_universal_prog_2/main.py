# TODO здесь писать код

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, number // 2 + 1):
        if number % i == 0:
            return False
    return True


def prime_index_list(iter_object):
    # new_list = list()
    # for index, value in enumerate(iter_object):
    #     if is_prime(index):
    #         new_list.append(value)
    return [value for index, value in enumerate(iter_object) if is_prime(index)]


print(prime_index_list({'key1': 'val1', 'key2': 'val2', 'key3': 'val3', 'key4': 'val4', 'key5': 'val5'}))
