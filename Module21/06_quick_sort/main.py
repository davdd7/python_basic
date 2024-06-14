# TODO здесь писать код


def hoar_sort(some_list):
    if len(some_list) <= 1:
        return some_list
    else:
        mid_list = list()
        min_list = list()
        max_list = list()

        for ind, val in enumerate(some_list):
            if val == some_list[-1]:
                if val not in mid_list:
                    mid_list.append(val)

            elif val > some_list[-1]:
                if val not in max_list:
                    max_list.append(val)

            elif val < some_list[-1]:
                if val not in min_list:
                    min_list.append(val)

        new_list = hoar_sort(min_list) + mid_list + hoar_sort(max_list)
        return new_list


lst = [3, 5, 8, 9, 7, 12, 25, 6, 4, 2, 9, 1, 8]

print(hoar_sort(lst))
