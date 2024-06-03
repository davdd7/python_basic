goods = {
    'Лампа': '12345',
    'Стол': '23456',
    'Диван': '34567',
    'Стул': '45678',
}

store = {
    '12345': [
        {'quantity': 27, 'price': 42},
    ],
    '23456': [
        {'quantity': 22, 'price': 510},
        {'quantity': 32, 'price': 520},
    ],
    '34567': [
        {'quantity': 2, 'price': 1200},
        {'quantity': 1, 'price': 1150},
    ],
    '45678': [
        {'quantity': 50, 'price': 100},
        {'quantity': 12, 'price': 95},
        {'quantity': 43, 'price': 97},
    ],
}

# TODO здесь писать код

for i_goods in goods:
    goods_total_qty = 0
    goods_total_price = 0
    unit_qty = 'штук'
    unit_price = 'рублей'

    for i_store in store:
        if goods[i_goods] == i_store:
            for j_store in store[i_store]:
                goods_total_qty += j_store['quantity']
                goods_total_price += j_store['quantity'] * j_store['price']

    if goods_total_qty % 10 == 1 and not goods_total_qty % 100 == 11:
        unit_qty = 'штука'
    elif 2 <= goods_total_qty % 10 <= 4 and not (12 <= goods_total_qty % 100 <= 14):
        unit_qty = 'штуки'

    if goods_total_price % 10 == 1 and not goods_total_price % 100 == 11:
        unit_price = 'рубль'
    elif 2 <= goods_total_price % 10 <= 4 and not (12 <= goods_total_price % 100 <= 14):
        unit_price = 'рубля'

    print('{name} - {qty} {unit_of_qty}, стоимость {price} {unit_of_price}'.format(
        name=i_goods,
        qty=goods_total_qty,
        unit_of_qty=unit_qty,
        price=goods_total_price,
        unit_of_price=unit_price
    ))
