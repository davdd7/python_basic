# TODO здесь писать код

import random


def quick_sort(some_lst, fst, lst):
    if fst >= lst:
        return
    else:
        i, j = fst, lst
        choice = random.choice(some_lst)

        while i <= j:
            while some_lst[i].medium_grade() < choice.medium_grade():
                i += 1
            while some_lst[j].medium_grade() > choice.medium_grade():
                j -= 1
            if i <= j:
                some_lst[i], some_lst[j] = some_lst[j], some_lst[i]
                i, j = i + 1, j - 1

        quick_sort(some_lst, fst, j)
        quick_sort(some_lst, i, lst)


class Student:
    def __init__(self, name, group, grade):
        self.name = name
        self.group = group
        self.grade = grade

    def medium_grade(self):
        return sum(self.grade) / 5

    def info(self):
        print('Имя: {}'.format(self.name))
        print('Группа: {}'.format(self.group))
        print('Оценки: {}'.format(self.grade))


names = ('Ваня', 'Петя', 'Саша', 'Юра', 'Олег', 'Давид')
surnames = ('Иванов', 'Петров', 'Сидоров', 'Юров', 'Ануфриев', 'Денсон')
groups = ('ИэУ-4', 'ТоРГ-7', 'ЛаПР-0', 'ОиКН-2')

stud_list = [Student((random.choice(surnames) + ' ' + random.choice(names)),
                     random.choice(groups), [random.randint(2, 5) for _ in range(5)]) for _ in range(10)]

quick_sort(stud_list, 0, len(stud_list) - 1)

for inf in stud_list:
    inf.info()
