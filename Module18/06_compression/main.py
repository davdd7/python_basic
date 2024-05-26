# TODO здесь писать код

def sym_count(txt, i_sym, a):
    cifer_list.append(text[sym_ind - a])
    cifer_list.append(str(count))


text = input('Введите строку: ')
cifer_list = []
count = 1

for sym_ind in range(len(text)):
    if text[sym_ind] == text[sym_ind - 1] and sym_ind != 0:
        count += 1

    elif sym_ind == (len(text) - 1) and text[sym_ind] != text[sym_ind - 1]:
        sym_count(text, sym_ind, 1)
        count = 1
        sym_count(text, sym_ind, 0)

    elif text[sym_ind] != text[sym_ind - 1] and sym_ind != 0:
        sym_count(text, sym_ind, 1)
        count = 1

code = ''.join(cifer_list)

print('Закодированная строка:', code)
