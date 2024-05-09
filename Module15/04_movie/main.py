films = ['Крепкий орешек', 'Назад в будущее', 'Таксист',
         'Леон', 'Богемская рапсодия', 'Город грехов',
         'Мементо', 'Отступники', 'Деревня']


# TODO здесь писать код

def set_favourite(favourite_list, films):
    film = input('Введите название фильма: ')
    check_film = 0
    for i_film in films:
        check_film += 1
        if film.lower() == i_film.lower():
            favourite_list.append(i_film)
            break

        elif film.lower() != i_film.lower() and check_film == len(films):
            print(f'Фильма {film} у нас нет :(')


favourite_list = []

fav_count = int(input('Сколько фильмов хотите добавить? '))

for question in range(fav_count):
    set_favourite(favourite_list, films)

print('Ваш список любимых фильмов:', favourite_list)
