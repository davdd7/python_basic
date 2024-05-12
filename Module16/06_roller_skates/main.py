# TODO здесь писать код
rollers_list = []
rollers_amt = int(input('Сколько коньков? '))
for _ in range(rollers_amt):
    rollers = int(input(f'Введите размер {_ + 1}-й пары: '))
    rollers_list.append(rollers)

human_list = []
human_amt = int(input('Сколько клиентов? '))
for _ in range(human_amt):
    human = int(input(f'Размер ноги {_ + 1}-го человека: '))
    human_list.append(human)

pairs = 0


for i_b in range(len(human_list)):
    for i_a in range(len(rollers_list)):
        if human_list[i_b] == rollers_list[i_a]:
            pairs += 1
            rollers_list.remove(rollers_list[i_a])
            break



print('\nНаибольшее количество людей, которые смогут взять ролики:', pairs)