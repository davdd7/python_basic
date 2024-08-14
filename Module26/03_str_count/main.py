# TODO здесь писать код
import os


def string_count(path_to_py, py_file):
    line_count = 0
    with open(os.path.join(path_to_py, py_file), 'r', encoding='utf-8') as file:
        for _ in file:
            line_count += 1
    yield line_count


def gen_files_path(path=os.path.sep):
    return os.walk(path)


def find_py_file(some_tuple):
    for i_doc in some_tuple[2]:
        if '.py' in i_doc:
            a = string_count(some_tuple[0], i_doc)
            print(some_tuple[0])
            print(i_doc)
            for i in a:
                print(i)
            print()


some_dir = gen_files_path(os.path.join('..'))
for i in some_dir:
    find_py_file(i)
