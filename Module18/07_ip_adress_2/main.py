# TODO здесь писать код

flag = True

ip_address = input('Введите IP-адрес: ').split('.')

if len(ip_address) != 4:
    print('Адрес — это четыре числа, разделённые точками.')
    flag = False
else:
    for num in ip_address:
        if str(num).isdigit():
            if int(num) > 255:
                print(int(num), 'превышает 255')
                flag = False
                break
            elif int(num) < 0:
                print(int(num), 'Должно быть больше 0')
                flag = False
                break

        else:
            print(str(num), '- не целое число')
            flag = False
            break


if flag:
    print('IP адрес корректен.')
