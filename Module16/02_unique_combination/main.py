# TODO здесь писать код

def merge_sorted_lists(list_1, list_2):
    list_1.extend(list_2)
    for i in sorted(list_1):
        if list_1.count(i) > 1:
            list_1.remove(i)
    return sorted(list_1)


# Пример использования:
list1 = [1, 3, 2, 5, 7, 9, 5, 7, 3]
list2 = [2, 4, 5, 6, 8, 10, 1, 5]
merged = merge_sorted_lists(list1, list2)
print(merged)