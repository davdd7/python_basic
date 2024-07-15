# TODO здесь писать код
import random


class Human:
    def __init__(self, name, home, satiety=50):
        self.name = name
        self.home = home
        self.satiety = satiety

    def eat(self):
        print(self.name, 'ест')
        self.satiety += 1
        self.home.food -= 1

    def work(self):
        print(self.name, 'работает')
        self.satiety -= 1
        self.home.money += 1

    def play(self):
        print(self.name, 'играет')
        self.satiety -= 1

    def buy_food(self):
        print(self.name, 'пошёл в магазин')
        self.home.food += 1
        self.home.money -= 1

    def start_live(self):
        cube = random.randint(1, 6)
        if self.satiety < 20:
            self.eat()
        elif self.home.food < 10:
            self.buy_food()
        elif self.home.money < 50:
            self.work()
        elif cube == 1:
            self.work()
        elif cube == 2:
            self.eat()
        else:
            self.play()


class Home:
    def __init__(self, food=50, money=0):
        self.money = money
        self.food = food


count = 0
home = Home()
human_1 = Human('Bob', home)
human_2 = Human('Tom', home)

while count < 365:
    count += 1
    print(count)
    human_1.start_live()
    human_2.start_live()
    if home.money < 0:
        print('Деньги кончились!')
        break
    elif home.food < 0:
        print('Еда кончилась')
        break
    elif human_1.satiety < 0:
        print('{} Умер с голода'.format(human_1.name))
        break
    elif human_2.satiety < 0:
        print('{} Умер с голода'.format(human_2.name))
        break

print('Прожили {} дней'.format(count))

