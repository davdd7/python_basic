# TODO здесь писать код

amt_of_pairs = int(input('Введите количество пар слов: '))
synonyms_pairs = dict()

for i_pair in range(amt_of_pairs):
    while True:
        print(i_pair + 1, 'пара:', end='')
        pair_in = input()
        # Я не понял как сделать, как в примере "первая пара", "вторая пара"... Что если их 40 пар...
        # Метода тоже не нашёл, который так делает с текстом.
        # Может это ради примера было? Поэтому просто цифры оставил (1, 2, 3 и т.д...)
        # Ну и добавил проверку на наличие разделителя)
        if pair_in.find(' - ') > -1:
            pair_list = pair_in.split(' - ')
            break
        else:
            print('Ошибка! Разделите синонимы тире с пробелами " - "')

    synonyms_pairs[pair_list[0]] = pair_list[1]

print(synonyms_pairs)

while True:
    flag = False
    word = input('Введите слово: ')

    for i_synonym in synonyms_pairs:
        if word.lower() == i_synonym.lower():
            print('Синоним:', synonyms_pairs[i_synonym])
            flag = True
            break
        elif word.lower() == synonyms_pairs[i_synonym].lower():
            print('Синоним:', i_synonym)
            flag = True
            break

    if flag:
        break
    else:
        print('Такого слова в словаре нет')

