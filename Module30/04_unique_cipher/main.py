# TODO здесь писать код
from collections import Counter


def count_unique_characters(msg: str) -> int:
    result = list(filter(lambda x: x == 1,
                         map(lambda x: Counter(msg).get(x),
                             Counter(msg))))
    return len(result)


if __name__ == '__main__':
    # Пример использования:
    message = "Today is a beautiful day! The sun is shining and the birds are singing."

    unique_count = count_unique_characters(message)
    print("Количество уникальных символов в строке:", unique_count)
