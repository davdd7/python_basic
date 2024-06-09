# TODO здесь писать код


def tpl_sorting(tpl_in):
    for _, tpl_val in enumerate(tpl_in):
        if not isinstance(tpl_val, int):
            return tpl_in
    return sorted(tpl_in)

# tup = (1, -5, 3, 2, [1, 'c', 9])
# print(tpl_sorting(tup))
