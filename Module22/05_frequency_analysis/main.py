# TODO здесь писать код

import os
import string


def frequency_dict(text_file):
    alphabet_dict = {}
    alpha_count = 0
    for i_line in text_file:
        for ind, sym in enumerate(i_line):
            if sym.lower() in string.ascii_lowercase:
                alpha_count += 1
                add_to_dict(sym.lower(), alphabet_dict)

    sorted(alphabet_dict)
    writing_file(alphabet_dict, alpha_count)


def add_to_dict(symbol, some_dict):
    if symbol in some_dict:
        some_dict[symbol] += 1
    else:
        some_dict[symbol] = 1


def writing_file(some_dict, count):
    analys_file = open(os.path.join('analysis.txt'), 'w', encoding='utf-8')
    for keys, values in some_dict.items():
        analys_file.write(keys + ' ' + str(round(values / count, 3)) + '\n')
    analys_file.close()


path_to_text = open(os.path.join('text.txt'))

frequency_dict(path_to_text)
