# TODO здесь писать код

text = input('Введите слово: ')

text_list = list(text)

right_count = -1
count = 0

for i in range(len(text_list) // 2):
    if text_list[i] != text_list[right_count]:
        print('\nСлово не является палиндромом!')
        break
    else:
        right_count -= 1
        count += 1

if count == len(text_list) // 2:
    print('\nСлово является палиндромом!')
