# TODO здесь писать код
import os


def error_log_generator(path_to_file):
    if os.path.exists(path_to_file):
        with open(path_to_file, 'r', encoding='utf-8') as file:
            for i_line in file:
                if 'ERROR' in i_line:
                    yield i_line



# При помощи модуля os (и функции join) сформируйте пути до файлов work_logs.txt и output.txt в папке data
# (output.txt может не быть в папке data, но его нужно будет там создать, при помощи кода)
input_file_path = os.path.join('data', 'work_logs.txt')
output_file_path = os.path.join('data', 'output.txt')
# Документация по join https://docs-python.ru/standart-library/modul-os-path-python/funktsija-join-modulja-os-path/

# Не забудьте проверить наличие файлов перед тем как начать работу с ними
# https://docs-python.ru/standart-library/modul-os-path-python/funktsija-exists-modulja-os-path/

with open(output_file_path, 'w', encoding='utf-8') as output:
    if os.path.exists(input_file_path):
        for error_line in error_log_generator(input_file_path):
            output.write(error_line)
print("Файл успешно обработан.")