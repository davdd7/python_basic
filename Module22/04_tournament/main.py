# TODO здесь писать код

import os


def tournament_list(some_path, some_list):
    for line in some_path:
        some_list.append(line.split())


def new_tournament_list(first_list):
    sec_tour_list = []
    k_pop = first_list.pop(0)
    k_point = int(k_pop[0])
    for mem_info in sorted(first_list):
        new_list = []
        if int(mem_info[2]) > k_point:
            new_list.append(mem_info[1][0] + '.')
            new_list.append(mem_info[0])
            new_list.append(mem_info[2])
            sec_tour_list.append(' '.join(new_list))
    return sec_tour_list


def write_new_dict(tour_list):
    second_tour_file = open(os.path.join('second.tour.txt'), 'a', encoding='utf-8')
    second_tour_file.write(str(len(tour_list)) + '\n' + '\n')

    for number, member in enumerate(tour_list):
        second_tour_file.write(str(number + 1) + ')' + member + '\n')

    second_tour_file.close()


first_tour_list = []

first_tour_path = open(os.path.join('first_tour.txt'), 'r', encoding='utf-8')
tournament_list(first_tour_path, first_tour_list)
first_tour_path.close()

write_new_dict(new_tournament_list(first_tour_list))
