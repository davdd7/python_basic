# TODO здесь писать код

flag = True

symbols = '@№$%^&*()\\'
file_name = input('Введите название файла: ')

for sym in symbols:
    if sym == file_name[0]:
        flag = False
        print('Ошибка: название начинается на один из специальных символов.')

if flag:
    if file_name.endswith('.txt') or file_name.endswith('.docx'):
        print('Файл назван верно')
    else:
        print('Ошибка: неверное расширение файла. Ожидалось .txt или .docx.')
