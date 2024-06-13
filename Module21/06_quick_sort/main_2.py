import random


def quick_sort(some_list, fst, lst):
    if fst >= lst:
        return
    else:
        i, j = fst, lst
        choice = some_list[random.randint(fst, lst)]

        while i <= j:
            while some_list[i] < choice:
                i += 1
            while some_list[j] > choice:
                j -= 1
            if i <= j:
                some_list[i], some_list[j] = some_list[j], some_list[i]
                i, j = i + 1, j - 1

        quick_sort(some_list, fst, j)
        quick_sort(some_list, i, lst)


num_list = [3, 5, 8, 9, 7, 12, 25, 6, 4, 2, 9, 1, 8]
quick_sort(num_list, fst=0, lst=(len(num_list) - 1))
print(num_list)
