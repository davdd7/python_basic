# TODO здесь писать код

text = input('Введите строку: ').split()

max_len = 0
max_i = 0

for word in text:
    if len(word) > max_len:
        max_len = len(word)
        max_i = text.index(word)

print('Самое длинное слово:', text[max_i])
print('Его длина:', max_len)