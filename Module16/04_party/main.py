guests = ['Петя', 'Ваня', 'Саша', 'Лиза', 'Катя']

# TODO здесь писать код


while True:
    print(f'Сейчас на вечеринке {len(guests)} гостей: {guests}')
    is_come = input('Гость пришёл или ушёл? ')
    if is_come == 'пора спать':
        print('\nВечеринка закончилась. Все легли спать.')
        break

    else:
        guest_name = input('Имя гостя: ')
        if is_come == 'пришёл' and len(guests) < 6:
            print(f'Привет, {guest_name}')
            guests.append(guest_name)
        elif is_come == 'пришёл' and len(guests) >= 6:
            print(f'Прости {guest_name}, но мест нет')
        elif is_come == 'ушёл' and (guest_name in guests):
            print(f'Пока, {guest_name}!')
            guests.remove(guest_name)
        elif is_come == 'ушёл' and (guest_name not in guests):
            print(f'{guest_name} нет на вечеринке!')
