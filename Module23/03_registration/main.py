# TODO здесь писать код

import os


def good_reg(some_user):
    with open(os.path.join('registrations_good.log'), 'a', encoding='utf-8') as good_log:
        good_log.write(some_user[:-1] + ' - Успешно записан!' + '\n')


def bad_reg(bad_exc, some_user):
    with open(os.path.join('registrations_bad.log'), 'a', encoding='utf-8') as bad_log:
        bad_log.write(some_user[:-1] + str(type(bad_exc)) + str(bad_exc) + '\n')


def check_user(user_info):
    try:
        user_list = user_info.split()
        if len(user_list) != 3:
            raise OverflowError(' - Ошибка!. Ожидалось "имя email возраст"')
        if not user_list[0].isalpha():
            raise ValueError(' - Некорректно указано имя')
        if '@' not in user_list[1] or '.' not in user_list[1]:
            raise ValueError(' - Некорректно указан EMAIL')
        if not 10 <= int(user_list[2]) <= 99:
            raise ValueError(' - Некорректно указан возраст')
        else:
            good_reg(user_info)
        return True
    except OverflowError as exc:
        bad_reg(exc, user_info)
    except ValueError as exc:
        bad_reg(exc, user_info)


with open(os.path.join('registrations.txt'), 'r', encoding='utf-8') as text_file:
    for i_line in text_file:
        check_user(i_line)
