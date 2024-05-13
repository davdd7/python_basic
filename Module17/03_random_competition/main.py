# TODO здесь писать код
import random


team_1 = [round(random.random() +
          random.randint(5, 9), 2)
          for _ in range(20)]

team_2 = [round(random.random() +
          random.randint(5, 9), 2)
          for _ in range(20)]

winner = []

for i in range(len(team_1)):
    if team_1[i] > team_2[i]:
        winner.append(team_1[i])
    else:
        winner.append(team_2[i])

print('Первая команда:', team_1)
print('Вторая команда:', team_2)
print('Победители тура:', winner)


