# TODO здесь писать код

def numbers_prt(num, count=0):
    if num <= 0:
        print('Число должно быть больше 0')
        return None
    if count < num:
        count += 1
        print(count)
        numbers_prt(num, count)


number = int(input('Введите число: '))

numbers_prt(number)
