# TODO здесь писать код


class Parent:
    def __init__(self, name, age, children=None):
        self.name = name
        self.age = age
        self.children = children or list()

    def info(self):
        print('Родитель: {}\nВозраст: {}'.format(self.name, self.age))
        print('Дети: ')
        if self.children:
            for i_child in self.children:
                print('Имя: {}. Возраст: {}. Спокойствие: {}. Сытость: {}'.
                      format(i_child.name, i_child.age, i_child.state, i_child.satiety))
        else:
            print('Детей нет')
        # В задании не написано про методы для ребенка, как предоставление инфо, например.
        # Было бы здорово его там реализвать, тогда конструкцию можно сократить до вызова метода.

    def calm_child(self):
        for i_child in self.children:
            i_child.state = True

    def feed_child(self):
        for i_child in self.children:
            i_child.satiety = True


class Child:
    def __init__(self, name, age, state=True, satiety=True):
        self.name = name
        self.age = age
        self.state = state
        self.satiety = satiety


def add_child(adult, kid):
    if adult.age - kid.age > 16:
        if not adult.children:
            adult.children = list()
            adult.children.append(kid)
        else:
            adult.children.append(kid)
    else:
        print('У {} разница с родителем меньше 16 лет. Это не его родитель'.format(kid.name))


parent = Parent('Bob', 23)

parent.info()

child_1 = Child('Mike', 4, False, True)
child_2 = Child('Den', 12)
child_3 = Child('Tom', 2, satiety=False)

add_child(parent, child_1)
add_child(parent, child_2)
add_child(parent, child_3)

parent.info()
parent.calm_child()
parent.info()
parent.feed_child()
parent.info()
