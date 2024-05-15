# TODO здесь писать код

text = input('Введите текст: ')


start_h = 0
stop_h = 0

for i_sym_1 in range(len(text)):
    if text[i_sym_1] == 'h':
        start_h = i_sym_1
        break

for i_sym_2 in range(len(text) - 1, -1, -1):
    if text[i_sym_2] == 'h':
        stop_h = i_sym_2
        break


print('Развёрнутая последовательность между первым и последним h:', text[stop_h - 1:start_h:-1])

