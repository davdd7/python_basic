# TODO здесь писать код
import os


def gen_files_path(path=os.path.sep):
    return os.walk(path)


def find_py_file(path=os.path.sep):
    for i_tuple in os.walk(path):
        for i_doc in i_tuple[2]:
            if '.py' in i_doc:
                line_count = 0
                with open(os.path.join(i_tuple[0], i_doc), 'r', encoding='utf-8') as file:
                    for _ in file:
                        if _ != '\n' and not _.startswith('#'):
                            line_count += 1
                print('\nPATH: {}\nNAME: {}\nCOUNT: {}'.format(i_tuple[0], i_doc, line_count))
                yield line_count


some_dir = find_py_file(os.path.join('..\\..'))
print('\nВсего строк:', sum(some_dir))
print()
# for i in some_dir:
#     print(i)
