# TODO здесь писать код

alphabet = [
    'а', 'б', 'в', 'г', 'д', 'е', 'ё', 'ж', 'з', 'и', 'й', 'к', 'л', 'м', 'н', 'о', 'п', 'р',
    'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ъ', 'ы', 'ь', 'э', 'ю', 'я'
]


def coding(text_in, sft):
    code = ''
    for i in text_in:
        if i != ' ':
            if (alphabet.index(i) + sft) >= len(alphabet):
                code += alphabet[(alphabet.index(i) + sft) % len(alphabet)]
            else:
                code += alphabet[alphabet.index(i) + sft]

        else:
            code += ' '
    return code


text = input('Введите текст: ')
shift = int(input('Введите сдвиг: '))

new_text = coding(text, shift)

print(new_text)
