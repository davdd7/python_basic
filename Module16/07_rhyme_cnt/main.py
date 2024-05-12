# TODO здесь писать код

hum_amt = int(input('Сколько людей в считалочке? '))

hum_elim = int(input('Какое число в считалке? '))
print(f'Значит выбывает каждое {hum_elim}-е число')

rhyme_list = list(range(1, hum_amt + 1))

a = 0
k = 0

while len(rhyme_list) > 1:
    print('\nТекущий круг людей:', rhyme_list)

    if hum_elim > len(rhyme_list):
        if a == -1:
            a = 0
        k = hum_elim % len(rhyme_list)
        print('Начало счёта с номера:', rhyme_list[a])
        if a + k >= len(rhyme_list):
            a = (a + k) % len(rhyme_list) - 1
        else:
            a = a + k - 1
        print('Выбывает человек под номером:', rhyme_list[a])
        rhyme_list.remove(rhyme_list[a])

    else:
        if a == -1:
            a = 0
        k = hum_elim
        print('Начало счёта с номера:', rhyme_list[a])
        if a + k >= len(rhyme_list):
            a = (a + k) % len(rhyme_list) - 1
        else:
            a = a + k - 1
        print('Выбывает человек под номером:', rhyme_list[a])
        rhyme_list.remove(rhyme_list[a])

print('\nОстался человек под номером:', rhyme_list[0])
