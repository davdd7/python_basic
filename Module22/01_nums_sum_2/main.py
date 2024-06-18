# TODO здесь писать код
import os


def text_sum(some_file, some_list):
    for i_line in some_file:
        some_num = ''
        for ind, sym in enumerate(i_line):
            if sym in numbers:
                some_num += sym
            if some_num and sym == ' ':
                some_list.append(int(some_num))
                some_num = ''

        some_list.append(int(some_num))


numbers = '0123456789'
text_nums = []

reading_file = open(os.path.join('numbers.txt'), 'r', encoding='utf-8')

text_sum(reading_file, text_nums)

reading_file.close()

writing_file = open(os.path.join('answer.txt'), 'w', encoding='utf-8')
writing_file.write(str(sum(text_nums)))
writing_file.close()

