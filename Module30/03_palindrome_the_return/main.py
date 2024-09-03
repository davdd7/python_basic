# TODO здесь писать код
from collections import Counter


def can_be_poly(some_str: str) -> bool:
    result = list(filter(lambda x: x % 2 != 0,
                         map(lambda x: Counter(some_str).get(x),
                             Counter(some_str))))
    return len(result) <= 1


if __name__ == '__main__':
    print(can_be_poly('abcba'))
    print(can_be_poly('abbbc'))
