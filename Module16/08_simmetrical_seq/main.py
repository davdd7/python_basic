# TODO здесь писать код

flag = True
k = 0

num_list = []
new_seq = []
amt = int(input('Кол-во чисел: '))

for i in range(amt):
    num = int(input('Число: '))
    num_list.append(num)

# Если нечётное количество симметричных эл-ов

for i_1 in range(len(num_list) // 2 - 2, len(num_list) - 1):
    if num_list[i_1 - 1] == num_list[i_1 + 1]:
        for i_2 in range(i_1 - 2, -1, -1):
            k += 1
            if i_1 + 1 + k > len(num_list) - 1:
                new_seq.append(num_list[i_2])

                flag = False
            elif num_list[i_1 - 1 - k] != num_list[i_1 + 1 + k]:
                break

# если чётное количество симметричных эл-ов

if flag:
    k = 0
    for i_3 in range(len(num_list) - 2, -1, -1):

        if num_list[i_3] == num_list[i_3 + 1]:
            for i_4 in range(i_3 - 1, -1, -1):
                k += 1
                if i_3 + 1 + k > len(num_list) - 1:
                    new_seq.append(num_list[i_4])

                    flag = False
                elif num_list[i_3 - k] != num_list[i_3 + 1 + k]:
                    break
        if k > 0:
            break

# Если симметрия отсутствует в последовательности

if flag:
    for i_seq_2 in range(len(num_list) - 2, -1, -1):
        new_seq.append(num_list[i_seq_2])

print('\nНужно чисел:', len(new_seq))
print('Сами числа:', new_seq)
