# TODO здесь писать код
import os


def sym_count(some_text):
    total_line_sym = 0
    for sym in some_text:
        if sym.isalpha():
            total_line_sym += 1
        elif not sym.isalpha() and sym != '\n':
            raise TypeError('Ошибка! В строке содержаться не только буквы! Имя не читается!')

    return total_line_sym


err_line = 0
total_name_sym = 0

with open(os.path.join('errors.log'), 'w', encoding='utf-8') as err_file:
    try:
        with open(os.path.join('people.txt'), 'r', encoding='utf-8') as file:
            for i_line in file:
                err_line += 1
                try:
                    total_name_sym += sym_count(i_line)
                    if sym_count(i_line) < 3:
                        raise ValueError('В строке {} "{}" меньше '
                                         '3-х символов!\n'.format(err_line, i_line[:-1]))
                except TypeError as exc:
                    err_file.write('Строка номер ' + str(err_line) + ' - '
                                   + str(type(exc)) + str(exc) + '\n')
                except ValueError as exc:
                    err_file.write(str(type(exc)) + ' ' + str(exc) + '\n')

    except FileNotFoundError:
        err_file.write('Ошибка! Файл не найден!\n')
    except Exception as exc:
        err_file.write('Что-то пошло не так\n')

    finally:
        err_file.write('\nОбщее количество символов {}.\nФайл прочитан'.format(total_name_sym))
