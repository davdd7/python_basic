# TODO здесь писать код

text = input('Введите текст: ')

original_dict = dict()
inverted_dict = dict()

for sym in text:
    if sym in original_dict:
        original_dict[sym] += 1
    else:
        original_dict[sym] = 1

print('Оригинальный словарь частот:')
for i in sorted(original_dict):
    print(i, ':', original_dict[i])

for j in original_dict:
    if original_dict[j] in inverted_dict:
        inverted_dict[original_dict[j]].append(j)
    else:
        inverted_dict[original_dict[j]] = list()
        inverted_dict[original_dict[j]].append(j)

print('\nИнвертированный словарь частот:')
for k in inverted_dict:
    print(k, ':', inverted_dict[k])

# Можно цикл создания инверт.списка вложить в вывод.
# Тогда он получится сортированный и без дополнительного цикла "for"