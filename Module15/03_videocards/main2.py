# Вариант № 2 который, как мне показалось, нужно сделать
# потому что функции del не было в уроках)
# ну и ,как мне показалось из задания, списков должно быть два)

cards_list = []
new_cards_list = []
count = 0
max = 0
cards_count = int(input('Количество видеокарт: '))

for i_card in range(cards_count):
    print(f'{i_card + 1} видеокарта:', end=' ')
    card = int(input())
    if card > max:
        max = card
    cards_list.append(card)

for i in cards_list:
    if i != max:
        new_cards_list.append(cards_list[count])
    count += 1


print('\nСтарый список видеокарт:', cards_list)
print('Новый список видеокарт:', new_cards_list)
