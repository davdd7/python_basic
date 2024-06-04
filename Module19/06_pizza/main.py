# TODO здесь писать код

order_amt = int(input('Введите количество заказов: '))

orders = dict()

for i_amt in range(order_amt):
    print('{}-й заказ: '.format(i_amt + 1), end='')
    order = input().split()

    if order[0] in orders:
        if order[1] in orders[order[0]]:
            orders[order[0]][order[1]] += int(order[2])
        else:
            orders[order[0]][order[1]] = int(order[2])
    else:
        orders[order[0]] = {
            order[1]: order[2]
                            }
        orders[order[0]][order[1]] = order[2]

for i_order in orders:
    print('{}:'.format(i_order))
    for j_name in orders[i_order]:

        print('     {}: {}'.format(j_name, orders[i_order][j_name]))
