# TODO здесь писать код
import re


if __name__ == '__main__':
    some_list = ['9999999999', '999999-999', '99999x9999',
                 '8764254654', '7654654852', '9765459621',
                 '986452356']
    req_num = r'[89]\d{9}'

    for ind, val in enumerate(some_list):
        if re.findall(req_num, val):
            print('{}-й телефон ({}): Всё в порядке'.format(ind + 1, val))
        else:
            print('{}-й телефон ({}): Не подходит'.format(ind + 1, val))


