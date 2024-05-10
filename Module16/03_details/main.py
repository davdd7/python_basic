shop = [['каретка', 1200], ['шатун', 1000], ['седло', 300],
        ['педаль', 100], ['седло', 1500], ['рама', 12000],
        ['обод', 2000], ['шатун', 200], ['седло', 2700]]

# TODO здесь писать код

name_of_prod = input('Введите название детали: ')
summ_of_prod = 0
cost_of_prod = 0

for i_prod in shop:
    if i_prod[0] == name_of_prod:
        summ_of_prod += 1
        cost_of_prod += i_prod[1]

print(f'Количество товара {name_of_prod}: {summ_of_prod}')
print('Общая стоимость товаров:', cost_of_prod)


