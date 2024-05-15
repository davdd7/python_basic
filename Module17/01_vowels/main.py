# TODO здесь писать код
vowels = ['а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я']
vow_list = []


def check_vowels(text_in):
    for i_text in list(text_in):
        for i_vowel in vowels:
            if i_text.lower() == i_vowel.lower():
                vow_list.append(i_vowel)


text = input('Введите текст: ')

check_vowels(text)

print('Список гласных букв:', vow_list)
print('Количество гласных:', len(vow_list))
