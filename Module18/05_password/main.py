# TODO здесь писать код

while True:
    password = input('Введите пароль: ')

    upper = 0
    numbers = 0

    for sym in password:
        if sym.isupper():
            upper += 1
        elif sym.isnumeric():
            numbers += 1

    if len(password) >= 8 and upper > 0 and numbers > 2:
        print('Пароль надёжный')
        break

    print('Пароль ненадёжный. Попробуйте ещё раз.')