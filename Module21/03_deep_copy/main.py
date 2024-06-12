import copy

site = {
    'html': {
        'head': {
            'title': 'Куплю/продам телефон недорого'
        },
        'body': {
            'h2': 'У нас самая низкая цена на iphone',
            'div': 'Купить',
            'p': 'продать'
        }
    }
}

# TODO здесь писать код


def find_element(elem_key, new_elem, in_dict):
    if isinstance(in_dict, dict):
        for i_key, i_val in in_dict.items():
            if i_key == elem_key:
                in_dict[i_key] = new_elem
            else:
                if find_element(elem_key, new_elem, i_val):
                    return find_element(elem_key, new_elem, i_val)
    else:
        return None


def create_new_site(site_dict, new_element):
    new_title = f'Куплю/продам {new_element} недорого'
    new_headline = f'У нас самая низкая цена на {new_element}'
    new_site = copy.deepcopy(site_dict)
    find_element('title', new_title, new_site)
    find_element('h2', new_headline, new_site)
    return new_site


print(site)

site_count = int(input('Сколько сайтов? '))
for _ in range(site_count):
    name_site = input('Введите название продукта: ')
    print('site=', create_new_site(site, name_site))




