# TODO здесь писать код

def numbers_summ(number):
    summ = 0
    while number > 0:
        summ += number % 10
        number //= 10
    return summ


def numbers_count(number):
    count = 0
    while number > 0:
        number //= 10
        count += 1
    return count


num = int(input('Введите число: '))
while num < 0:
    print('Ошибка ввода! Число должно быть положительным! Повторите ввод!')
    num = int(input('Введите число: '))
print()
print(f'Сумма чисел: {numbers_summ(num)}')
print(f'Количество чисел: {numbers_count(num)}')
print(f'Разность суммы и количества чисел: {numbers_summ(num) - numbers_count(num)}')
