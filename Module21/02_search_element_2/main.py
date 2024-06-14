# TODO здесь писать код
site = {
	'html': {
		'head': {
			'title': 'Мой сайт'
		},
		'body': {
			'h2': 'Здесь будет мой заголовок',
			'div': 'Тут, наверное, какой-то блок',
			'p': 'А вот здесь новый абзац'
		}
	}
}


def find_key(wh_key, some_dict, deep=None):
	if isinstance(some_dict, dict):
		for i_key, i_value in some_dict.items():
			if wh_key == i_key:
				return i_value

			if deep:
				deep -= 1
				if find_key(wh_key, i_value, deep):
					return find_key(wh_key, i_value, deep)
			elif deep == 0:
				return None
			else:
				if find_key(wh_key, i_value):
					return find_key(wh_key, i_value)

	else:
		return None


# def find_key(wh_key, some_dict, deep=None):
# 	if wh_key in some_dict:
# 		return some_dict[wh_key]
#
# 	for i_obj in some_dict.values():
# 		if isinstance(i_obj, dict):
#
# 			if deep:
# 				deep -= 1
# 				if find_key(wh_key, i_obj, deep):
# 					return find_key(wh_key, i_obj, deep)
# 			elif deep == 0:
# 				return None
# 			else:
# 				if find_key(wh_key, i_obj):
# 					return find_key(wh_key, i_obj)
# 	else:
# 		return None


def need_deep():
	question = input('Хотите ввести максимальную глубину? Y/N: ')
	if question.lower() == 'y':
		deep = int(input('Введите глубину: '))
		return deep
	elif question.lower() == 'n':
		return None
	else:
		return need_deep()


which_key = input('Введите искомый ключ: ')
deep_in = need_deep()
needed_val = find_key(which_key, site, deep_in)

print(needed_val)
