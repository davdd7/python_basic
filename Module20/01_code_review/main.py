students = {
    1: {
        'name': 'Bob',
        'surname': 'Vazovski',
        'age': 23,
        'interests': ['biology, swimming']
    },
    2: {
        'name': 'Rob',
        'surname': 'Stepanov',
        'age': 24,
        'interests': ['math', 'computer games', 'running']
    },
    3: {
        'name': 'Alexander',
        'surname': 'Krug',
        'age': 22,
        'interests': ['languages', 'health food']
    }
}


# def f(dict):
#     lst = []
#     string = ''
#     for i in dict:
#         lst += (dict[i]['interests'])
#         string += dict[i]['surname']
#     cnt = 0
#     for s in string:
#         cnt += 1
#     return lst, cnt
#
#
# pairs = []
# for i in students:
#     pairs += (i, students[i]['age'])
#
#
# my_lst = f(students)[0]
# l = f(students)[1]
# print(my_lst, l)

# TODO исправить код


def stud_check_info(stud_dict):
    if len(stud_dict) != 0:
        interests = set()
        surname_len = 0
        for student_id, student_info in stud_dict.items():
            try_interest = student_info.get('interests')

            if try_interest:
                for _, stud_interests in enumerate(try_interest):
                    interests.add(stud_interests)

            surname_len += len(student_info['surname'])
        return surname_len, interests
    else:
        return 'Ошибка', 'Ошибка'


# По заданию написано, что сперва должны выводиться пара ID - возраст
# Поэтому их не засунул в общую функцию

age_pairs = list()
for stud_id, stud_info in students.items():
    age_pairs.append((stud_id, stud_info['age']))

print('Список пар "ID студента — возраст":', age_pairs)

students_surname_len, students_interests_set = stud_check_info(students)

print('Полный список интересов всех студентов:', students_interests_set)
print('Общая длина всех фамилий студентов:', students_surname_len)
