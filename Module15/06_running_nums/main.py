# TODO здесь писать код

started_list = [5, 7, 9, 13]
new_list = []
k = int(input('Сдвиг: '))
while k < 1:
    print('Сдвиг должен быть больше нуля! Повторите ввод!')
    k = int(input('Сдвиг: '))
print('Изначальный список: ', started_list)

for i in range(len(started_list)):
    if k < len(started_list):
        new_list.append(started_list[i - k])
    else:
        k %= len(started_list)
        new_list.append(started_list[i - k])


started_list = new_list

print('Новый список: ', started_list)

