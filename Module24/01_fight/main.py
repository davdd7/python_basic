# TODO здесь писать код
import random


class Unit:
    def __init__(self):
        self.health_point = 100
        self.name = 'Воин'


warrior_1 = Unit()
warrior_2 = Unit()

while warrior_1.health_point > 0 and warrior_2.health_point > 0:
    punch = random.randint(1, 2)
    if punch == 1:
        warrior_2.health_point -= 20
        print('Воин 1 ударил. У Воина 2 осталось {} здоровья'.format(warrior_2.health_point))
    else:
        warrior_1.health_point -= 20
        print('Воин 2 ударил. У Воина 1 осталось {} здоровья'.format(warrior_1.health_point))

if warrior_1.health_point == 0:
    print('\nВоин 2 победил')
else:
    print('\nВоин 1 победил')