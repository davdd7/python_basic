# TODO здесь писать код

text = input('Введите строку: ')

palindrome_dict = dict()

count = 0

for sym in text:
    if sym in palindrome_dict:
        palindrome_dict[sym] += 1
    else:
        palindrome_dict[sym] = 1

for i_palindrome in palindrome_dict:
    if palindrome_dict[i_palindrome] % 2 != 0:
        count += 1

if count > 1:
    print('Нельзя сделать палиндром')
else:
    print('Можно сделать палиндром')

