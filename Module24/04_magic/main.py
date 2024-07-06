# TODO здесь писать код

class Water:
    def __add__(self, other):
        if Air():
            return Storm()
        elif Fire():
            return Steam()
        elif Earth():
            return Dirt()
        else:
            print('Элементы нельзя объединить')


class Air:
    def __add__(self, other):
        if Water():
            return Storm()
        elif Fire():
            return Lightning()
        elif Earth():
            return Dust()
        else:
            print('Элементы нельзя объединить')


class Fire:
    def __add__(self, other):
        if Water():
            return Steam()
        elif Air():
            return Lightning()
        elif Earth():
            return Lava()
        else:
            print('Элементы нельзя объединить')


class Earth:
    def __add__(self, other):
        if Water():
            return Dirt()
        elif Air():
            return Dust()
        elif Fire():
            return Lava()
        else:
            print('Элементы нельзя объединить')


class Storm:
    info = 'Шторм'


class Steam:
    info = 'Пар'


class Dirt:
    info = 'Грязь'


class Lightning:
    info = 'Молния'


class Dust:
    info = 'Пыль'


class Lava:
    info = 'Лава'


try:
    a = Earth()
    b = Water()
    c = a + b
    print(c.info)
except TypeError:
    print('Элементы нельзя объединиить')
except Exception as exc:
    print(type(exc), exc)
