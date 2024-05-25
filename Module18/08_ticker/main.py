# TODO здесь писать код
flag = True

str_1 = input('Введите первую строку: ')
str_2 = input('Введите вторую строку: ')

for i in range(len(str_1)):
    testing = [str_1[i_sym - i] for i_sym in range(len(str_1))]
    if ''.join(testing) == str_2:

        print('Первая строка получается из второй со сдвигом {}'.format(i))
        flag = False
        break
    testing.clear()

if flag:
    print('Первую строку нельзя получить из второй с помощью циклического сдвига.')
