# TODO здесь писать код
import os


def string_count(path_to_py, py_file):
    line_count = 0
    with open(os.path.join(path_to_py, py_file), 'r', encoding='utf-8') as file:
        for _ in file:
            if _ != '\n' and not _.startswith('#'):
                line_count += 1
    yield line_count


def gen_files_path(path=os.path.sep):
    return os.walk(path)


def find_py_file(some_tuple):
    count = 0
    for i_doc in some_tuple[2]:
        if '.py' in i_doc:
            count += sum(string_count(some_tuple[0], i_doc))
            print(some_tuple[0])
            print(i_doc)
            print(count)
            print()
    yield count


some_dir = gen_files_path(os.path.join('..'))
count = 0
for i in some_dir:
    count += sum(find_py_file(i))

print(count)
