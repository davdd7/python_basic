# TODO здесь писать код

def repeat(text_in):
    entering = int(input(text_in))

    while entering < 0 or entering > 200:
        print('Ошибка ввода!')
        entering = int(input(text_in))

    return entering


containers_count = int(input('Введите количество контейнеров: '))
containers_list = []

for i in range(containers_count):
    text_in_1 = f'Введите вес {i + 1} контейнера: '
    container_weight = repeat(text_in_1)
    if i > 0 and container_weight > containers_list[-1]:
        print('Ошибка ввода! Число не должно превышать предыдущее!')
        container_weight = repeat(text_in_1)
    else:
        containers_list.append(container_weight)

print()
text_in_2 = 'Введите вес нового контейнера: '
new_container = repeat(text_in_2)

i_count = 0
for i_container in containers_list:
    if new_container >= i_container:
        print('Номер, который получит новый контейнер:', i_count + 1)
        break
    i_count += 1
