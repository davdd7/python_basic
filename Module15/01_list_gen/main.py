# TODO здесь писать код

numbers = []
num_to_list = 1

last_num = int(input('Введите конечное число списка: '))

while num_to_list <= last_num:
    numbers.append(num_to_list)
    num_to_list += 2

print(numbers)
