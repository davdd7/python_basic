nice_list = [1, 2, [3, 4], [[5, 6, 7], [8, 9, 10]],
             [[11, 12, 13], [14, 15], [16, 17, 18]]]

# TODO здесь писать код


def rectifier(some_list, new_list):

    for ind, val in enumerate(some_list):

        if not isinstance(val, list):
            new_list.append(val)
        else:
            rectifier(val, new_list)


rectify_list = list()
rectifier(nice_list, rectify_list)
print(rectify_list)
