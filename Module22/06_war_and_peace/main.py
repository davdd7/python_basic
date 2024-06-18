# TODO здесь писать код

import zipfile
import io
import os


def sym_count(some_dict, sym):
    if sym in some_dict:
        some_dict[sym] += 1
    else:
        some_dict[sym] = 1


def open_zip(path_to_zip):
    arch_op = zipfile.ZipFile(path_to_zip, 'r')
    file_list = arch_op.namelist()
    total_dict = {}

    with arch_op.open(file_list[0]) as file:
        with io.TextIOWrapper(file, encoding='utf-8') as text_file:
            for i_line in text_file:
                for symbol in i_line:
                    if symbol.isalnum():
                        sym_count(total_dict, symbol)

            text_file.close()

    arch_op.close()
    new_list = sorted(total_dict.items(), key=lambda item: item[1], reverse=True)

    write_file(new_list)


def write_file(some_list):
    new_text_file = open(os.path.join('sym_count.txt'), 'w', encoding='utf-8')
    for i_symbol in some_list:
        new_text_file.write('Количество ' + i_symbol[0] +
                            ': ' + str(i_symbol[1]) + '\n')


zip_path = 'voina-i-mir.zip'
open_zip(zip_path)
