# TODO здесь писать код

def check_abscense(arr_1, arr_2, arr_3, total_list):
    for i_arr in arr_1:
        if i_arr not in arr_2 and i_arr not in arr_3:
            total_list.append(i_arr)


def recit(enum):
    for i_enum in enum:
        print(i_enum, end=' ')


array_1 = [1, 5, 10, 20, 40, 80, 100]
array_2 = [6, 7, 20, 80, 100]
array_3 = [3, 4, 15, 20, 30, 70, 80, 120]

list_1 = list()
list_2 = list()

for i in array_1:
    if i in array_2 and i in array_3:
        list_1.append(i)

check_abscense(array_1, array_2, array_3, list_2)
check_abscense(array_2, array_3, array_1, list_2)
check_abscense(array_3, array_1, array_2, list_2)

print('Решение без множеств')
print('Пересечение:', end=' ')
recit(list_1)

print('\nОтсутствие:', end=' ')
recit(list_2)

set_1 = set(array_1).intersection(set(array_2), set(array_3))
set_2 = set(array_1).symmetric_difference(set(array_2).union(set(array_3)))

print('\nРешение с множествами')
print('Пересечение:', end=' ')
recit(set_1)

print('\nОтсутствие:', end=' ')
recit(set_2)
