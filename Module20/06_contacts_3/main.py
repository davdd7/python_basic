# TODO здесь писать код

def add_contact(contact_dict_1):
    flag_1 = True
    name = input('Введите имя и фамилию через пробел: ').split()
    for i_key, _ in contact_dict_1.items():
        if do_lower_name(name) == do_lower_name(i_key):
            print('Ошибка! Человек с таким именем уже есть в списке')
            flag_1 = False
            break

    if flag_1:
        contact_dict_1[tuple(name)] = int(input('Введите номер телефона: '))


def find_contact(contact_dict_2):
    surname = input('Введите фамилию для поиска контакта: ')
    for i_names, phone_numbers in contact_dict_2.items():
        if surname.lower() in do_lower_name(i_names):
            print(i_names[0], i_names[1], phone_numbers)


def do_lower_name(name_tpl):
    new_tpl = list()
    for _, name in enumerate(name_tpl):
        new_tpl.append(name.lower())
    return tuple(new_tpl)


contacts = dict()

while True:
    print()
    if len(contacts) > 0:
        print('Текущий список контактов:')
        print(contacts)
    print('1 - чтобы добавить контакт\n2 - чтобы найти по фамилии')
    what_to_do = input('Введите действие: ')
    if what_to_do == '1':
        add_contact(contacts)
    elif what_to_do == '2':
        find_contact(contacts)
    else:
        print('Ошибка ввода. Повторите.')
