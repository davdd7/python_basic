# TODO здесь писать код

import random


errors = ('Не повезло', 'Случайная ошибка', 'Привет исключение', 'В другой раз')

total_sum = 0
try:
    with open('out_file.txt', 'a', encoding='utf-8') as file:
        while total_sum <= 777:
            number = int(input('Введите число: '))
            total_sum += number
            file.write(str(number) + '\n')
            if random.randint(1, 13) == 1:
                raise Exception(random.choice(errors))

except Exception as exc:
    print(exc)
