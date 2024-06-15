# TODO здесь писать код
import os


def file_to_list(some_file):
    some_list = [i_line for i_line in some_file]
    reading_file(some_list)


def reading_file(some_list):
    some_list.reverse()
    for index, symbol in enumerate(some_list):
        if index == 0:
            print(symbol)
        else:
            print(symbol, end='')


text_file = open(os.path.join('zen.txt'))

file_to_list(text_file)
text_file.close()
