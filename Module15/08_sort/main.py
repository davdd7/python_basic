# TODO здесь писать код

some_list = [1, 4, -3, 0, 10, -7, 6, 2, -24]
print('Изначальный список:', some_list)
for _ in range(len(some_list)):
    count = -1
    for i in some_list:
        if some_list[count + 1] <= some_list[count] and count != -1:
            changing = some_list[count]
            some_list[count] = some_list[count + 1]
            some_list[count + 1] = changing

        count += 1

print('Отсортированный список:', some_list)

