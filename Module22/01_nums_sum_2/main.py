# TODO здесь писать код
import os


numbers = '0123456789'
text_nums = []

reading_file = open(os.path.join('numbers.txt'), 'r', encoding='utf-8')

for i_line in reading_file:
    some_num = ''
    for ind, sym in enumerate(i_line):
        if sym in numbers:
            some_num += sym
        if some_num and sym == ' ':
            text_nums.append(int(some_num))
            some_num = ''

    text_nums.append(int(some_num))

reading_file.close()

writing_file = open(os.path.join('answer.txt'), 'w', encoding='utf-8')
writing_file.write(str(sum(text_nums)))
writing_file.close()

