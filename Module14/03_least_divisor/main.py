# TODO здесь писать код
import math


def least_div(number):

    for i in range(2, number // 2 + 1):
        if number % i == 0:
            return i
    else:
        return number


num = int(input('Введите число: '))
while num < 1:
    print('Число должно быть больше 1! Повторите ввод!')
    num = int(input('Введите число: '))


print('Наименьший делитель, отличный от единицы:', least_div(num))
