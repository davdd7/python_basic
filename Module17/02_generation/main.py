# TODO здесь писать код

nums_amt = int(input('Введите длину списка: '))
gen_list = [1 if (i % 2 == 0)
            else i % 5
            for i in range(nums_amt)]

print('Результат', gen_list)