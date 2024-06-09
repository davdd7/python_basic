# TODO здесь писать код

import random


def check_pair_1(rand_list_1):
    count = 0
    new_list_1 = list()
    pair_list = list()
    for _, val in enumerate(rand_list_1):
        count += 1
        if count < 2:
            pair_list.append(val)
        elif count == 2:
            pair_list.append(val)
            new_list_1.append(tuple(pair_list))
            pair_list.clear()
            count = 0

    return new_list_1


def check_pair_2(rand_list_2):
    return [(rand_list_2[index - 1], value)
            for index, value in enumerate(rand_list_2)
            if index % 2 != 0]


original_list = [random.randint(0, 10) for _ in range(10)]
print('Оригинальный список', original_list)
print('Новый список 1:', check_pair_1(original_list))
print('Новый список 2:', check_pair_2(original_list))
