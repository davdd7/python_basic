# TODO здесь писать код
import os


def weight(some_path, catalog_count=0, file_count=0, full_weight=0):

    for i_file in os.listdir(some_path):
        path_to_file = os.path.join(some_path, i_file)
        if os.path.isdir(path_to_file):
            catalog_count += 1
            catalog_count, file_count, full_weight = weight(path_to_file, catalog_count, file_count, full_weight)
        if os.path.isfile(path_to_file):
            file_count += 1
            full_weight += os.path.getsize(path_to_file)
    return catalog_count, file_count, full_weight


test_path = os.path.abspath(os.path.join('..', '..'))

cat_cnt, file_cnt, full_size = weight(test_path)
print(test_path)
print('Размер каталога в (Кб):', round(full_size / 1024, 2))
print('Количество подкаталогов:', cat_cnt)
print('Количество файлов:', file_cnt)

