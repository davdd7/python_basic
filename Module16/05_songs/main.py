violator_songs = [
    ['World in My Eyes', 4.86],
    ['Sweetest Perfection', 4.43],
    ['Personal Jesus', 4.56],
    ['Halo', 4.9],
    ['Waiting for the Night', 6.07],
    ['Enjoy the Silence', 4.20],
    ['Policy of Truth', 4.76],
    ['Blue Dress', 4.29],
    ['Clean', 5.83]
]

# TODO здесь писать код


special_list = []
lstg_time = 0

songs_amt = int(input('Сколько песен добавить? '))

for _ in range(songs_amt):
    print(f'Название {_ + 1}-й песни: ', end='')
    which_song = input()
    for songs in violator_songs:
        if songs[0] == which_song:
            special_list.append(songs)
            lstg_time = round(lstg_time + songs[1], 2)


print('\nОбщее время звучания песен:', lstg_time)


