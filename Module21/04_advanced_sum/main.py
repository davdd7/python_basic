# TODO здесь писать код

def new_sum(numbers, count=0):
    if isinstance(numbers, dict):
        for i_key, i_val in numbers.items():
            if isinstance(i_key, int):
                count += i_key
            if isinstance(i_val, int):
                count += i_val
            else:
                count += new_sum(i_val)

    elif (isinstance(numbers, list)
          or isinstance(numbers, set)
          or isinstance(numbers, tuple)):
        for ind, val in enumerate(numbers):
            if isinstance(val, int):
                count += val
            else:
                count += new_sum(val)

    elif isinstance(numbers, int):
        count += numbers
    return count


# b = new_sum((1, [1, 2, 3], 3, {'gf': 3, 1: 2}))
# print(b)
