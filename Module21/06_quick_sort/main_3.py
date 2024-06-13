import random


def quick_sort(some_list):
    if len(some_list) <= 1:
        return some_list
    else:
        choice = random.choice(some_list)
        left_part = [l for l in some_list if l < choice]
        mid_part = [choice] * some_list.count(choice)
        right_part = [r for r in some_list if r > choice]

        return quick_sort(left_part) + mid_part + quick_sort(right_part)


num_list = [3, 5, 8, 9, 7, 12, 25, 6, 4, 2, 9, 1, 8]
new_list = quick_sort(num_list)
print(new_list)
