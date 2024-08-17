# TODO здесь писать код
import os


def gen_files_path(path=os.path.sep):
    return os.walk(path)


some_dir = gen_files_path(os.path.join('..'))
for i in some_dir:
    print(i)
