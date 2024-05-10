# TODO здесь писать код

participants_list = ['Артемий', 'Борис', 'Влад', 'Гоша', 'Дима', 'Евгений', 'Женя', 'Захар']
first_day = []

for i in range(8):
    if i % 2 == 0:
        first_day.append(participants_list[i])

print('Первый день:', first_day)
