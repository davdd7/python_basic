# TODO здесь писать код
# Вариант № 1 который обнаружил случайно с удалением значений из списка через del))
# я подумал, что количество списков ассортимента не должно копиться,
# а они должны удаляться)

cards_list = []
count = 0
max = 0
cards_count = int(input('Количество видеокарт: '))


for i_card in range(cards_count):
    print(f'{i_card + 1} видеокарта:', end=' ')
    card = int(input())
    if card > max:
        max = card
    cards_list.append(card)


print('\nСтарый список видеокарт:', cards_list)

for i in cards_list:
    if i == max:
        del cards_list[count]
    count += 1

print('Новый список видеокарт:', cards_list)






