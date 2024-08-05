class Hero:
    """
    Базовый класс героев

    __hp: здоровье персонажа
    __power: сила персонажа
    __is_alive: жизнь персонажа

    Args:
        name (str): имя персонажа

    Attributes:
        max_hp (int): здоровье
        start_power (float): сила
    """
    # Базовый класс, который не подлежит изменению
    # У каждого наследника будут атрибуты:
    # - Имя
    # - Здоровье
    # - Сила
    # - Жив ли объект
    # Каждый наследник будет уметь:
    # - Атаковать
    # - Получать урон
    # - Выбирать действие для выполнения
    # - Описывать своё состояние

    max_hp = 150
    start_power = 10

    def __init__(self, name):
        self.name = name
        self.__hp = self.max_hp
        self.__power = self.start_power
        self.__is_alive = True

    def get_hp(self):
        """
        Геттер для здоровья

        :return: здоровье
        :rtype: float
        """
        return self.__hp

    def set_hp(self, new_value):
        """
        Установка значения здоровья

        :param new_value: новое значения здоровья

        """
        self.__hp = max(new_value, 0)

    def get_power(self):
        """
        Геттер для силы персонажа

        :return: возвращает силу
        :rtype: float
        """
        return self.__power

    def set_power(self, new_power):
        """
        Сеттер силы персонажа

        :param new_power: Новая сила

        """
        self.__power = new_power

    def is_alive(self):
        return self.__is_alive

    # Все наследники должны будут переопределять каждый метод базового класса (кроме геттеров/сеттеров)
    # Переопределенные методы должны вызывать методы базового класса (при помощи super).
    # Методы attack и __str__ базового класса можно не вызывать (т.к. в них нет кода).
    # Они нужны исключительно для наглядности.
    # Метод make_a_move базового класса могут вызывать только герои, не монстры.
    def attack(self, target):
        """
        Метод для нанесения урона

        :param target: цель, которой наносится урон

        """

        # Каждый наследник будет наносить урон согласно правилам своего класса
        raise NotImplementedError("Вы забыли переопределить метод Attack!")

    def take_damage(self, damage):
        """
        Получение урона

        :param damage: урон, который получает персонаж

        """
        # Каждый наследник будет получать урон согласно правилам своего класса

        # При этом у всех наследников есть общая логика, которая определяет жив ли объект.
        print("\t", self.name, "Получил удар с силой равной = ", round(damage),
              ". Осталось здоровья - ", round(self.get_hp()))
        # Дополнительные принты помогут вам внимательнее следить за боем и изменять стратегию,
        # чтобы улучшить выживаемость героев
        if self.get_hp() <= 0:
            self.__is_alive = False

    def make_a_move(self, friends, enemies):
        """
        Ход персонажа

        :param friends: список команды друзей
        :param enemies: список команды противников

        """
        print(self.name, 'делает ход')
        # С каждым днём герои становятся всё сильнее.
        self.set_power(self.get_power() + 0.1)

    def __str__(self):
        # Каждый наследник должен выводить информацию о своём состоянии, чтобы вы могли отслеживать ход сражения
        raise NotImplementedError("Вы забыли переопределить метод __str__!")


class Healer(Hero):
    # Целитель:
    def __init__(self, name):
        super().__init__(name)
        self.magic_power = self.get_power() * 3
# Атрибуты:
    # - магическая сила - равна значению НАЧАЛЬНОГО показателя силы умноженному на 3 (self.__power * 3)

    def __str__(self):
        return 'Name: {0} | HP: {1}'.format(self.name, self.get_hp())
    # Методы:
    # - атака - может атаковать врага, но атакует только в половину силы self.__power

    def attack(self, target):
        print(self.name, 'атакует', target)
        target.take_damage(round(self.magic_power / 2))

    # - получение урона - т.к. защита целителя слаба - он получает на 20% больше урона (1.2 * damage)
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage * 1.2)
        super().take_damage(damage * 1.2)
    # - исцеление - увеличивает здоровье цели на величину равную своей магической силе

    def heal(self, target):
        target.set_hp(target.get_hp() + self.magic_power)
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии
    # выполняет ОДНО из действий (атака,
    # исцеление) на выбранную им цель

    def make_a_move(self, friends, enemies):
        super().make_a_move(friends, enemies)
        low_hp_friend = None
        for i_friend in friends:
            if low_hp_friend:
                if i_friend.get_hp() < low_hp_friend.get_hp():
                    low_hp_friend = i_friend
            else:
                low_hp_friend = i_friend
        if low_hp_friend.get_hp() < 150:
            print(self.name, 'лечит', low_hp_friend)
            self.heal(low_hp_friend)
        else:
            low_hp_monster = None
            for i_monster in enemies:
                if low_hp_monster:
                    if i_monster.get_hp() < low_hp_monster.get_hp():
                        low_hp_monster = i_monster
                else:
                    low_hp_monster = i_monster
            self.attack(low_hp_monster)


class Tank(Hero):
    # Танк:
    def __init__(self, name):
        super().__init__(name)
        self.defense = 1
        self.is_shield = False

    def __str__(self):
        return 'Name: {0} | HP: {1}'.format(self.name, self.get_hp())
    # Атрибуты:
    # - показатель защиты - изначально равен 1, может увеличиваться и уменьшаться
    # - поднят ли щит - танк может поднимать щит, этот атрибут должен показывать поднят ли щит в данный момент
    # Методы:
    # - атака - атакует, но т.к. доспехи очень тяжелые - наносит половину урона (self.__power)

    def attack(self, target):
        print(self.name, 'атакует', target)
        target.take_damage(round(self.get_power() / 2))
    # - получение урона - весь входящий урон делится на показатель защиты (damage/self.defense)
    # и только потом отнимается от здоровья

    def take_damage(self, damage):
        self.set_hp(self.get_hp() - (damage / self.defense))
        super().take_damage(damage / self.defense)
    # - поднять щит - если щит не поднят - поднимает щит. Это увеличивает показатель брони в 2 раза,
    # но уменьшает показатель силы в 2 раза.

    def shield_up(self):
        if not self.is_shield:
            print(self.name, 'поднимает щит')
            self.is_shield = True
            self.defense *= 2
            self.set_power(self.get_power() * 2)
        else:
            print(self.name, 'щит уже поднят')
    # - опустить щит - если щит поднят - опускает щит. Это уменьшает показатель брони в 2 раза,
    # но увеличивает показатель силы в 2 раза.

    def shield_down(self):
        if self.is_shield:
            print(self.name, 'опускает щит')
            self.is_shield = False
            self.defense /= 2
            self.set_power(self.get_power() / 2)
        else:
            print(self.name, 'щит уже опущен')
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО
    # из действий (атака,
    # поднять щит/опустить щит) на выбранную им цель

    def make_a_move(self, friends, enemies):
        super().make_a_move(friends, enemies)
        if self.is_shield:
            if self.get_hp() >= 110:
                self.shield_down()
            if self.is_shield:
                low_hp_monster = None
                for i_monster in enemies:
                    if low_hp_monster:
                        if i_monster.get_hp() < low_hp_monster.get_hp():
                            low_hp_monster = i_monster
                    else:
                        low_hp_monster = i_monster
                self.attack(low_hp_monster)
        else:
            if self.get_hp() < 110:
                self.shield_up()
            if not self.is_shield:
                low_hp_monster = None
                for i_monster in enemies:
                    if low_hp_monster:
                        if i_monster.get_hp() < low_hp_monster.get_hp():
                            low_hp_monster = i_monster
                    else:
                        low_hp_monster = i_monster
                self.attack(low_hp_monster)


class Attacker(Hero):
    # Убийца:
    def __init__(self, name):
        super().__init__(name)
        self.power_multiply = 1

    def __str__(self):
        return 'Name: {0} | HP: {1}'.format(self.name, self.get_hp())
    # Атрибуты:
    # - коэффициент усиления урона (входящего и исходящего)
    # Методы:
    # - атака - наносит урон равный показателю силы (self.__power) умноженному на коэффициент усиления урона
    # (self.power_multiply)
    # после нанесения урона - вызывается метод ослабления power_down.

    def attack(self, target):
        print(self.name, 'атакует', target)
        target.take_damage(round(self.get_power() * self.power_multiply))
        self.power_down()
    # - получение урона - получает урон равный входящему урона умноженному на половину коэффициента усиления урона -
    # damage * (self.power_multiply / 2)

    def take_damage(self, damage):
        self.set_hp(self.get_hp() - (damage * (self.power_multiply / 2)))
        super().take_damage(damage * (self.power_multiply / 2))
    # - усиление (power_up) - увеличивает коэффициента усиления урона в 2 раза

    def power_up(self):
        print(self.name, 'увеличивает силу')
        self.power_multiply *= 2
    # - ослабление (power_down) - уменьшает коэффициента усиления урона в 2 раза

    def power_down(self):
        print(self.name, 'уменьшает силу')
        self.power_multiply /= 2

    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии
    # выполняет ОДНО из действий (атака,
    # усиление, ослабление) на выбранную им цель

    def make_a_move(self, friends, enemies):
        super().make_a_move(friends, enemies)
        if self.power_multiply <= 1:

            self.power_up()
        else:
            low_hp_monster = None
            for i_monster in enemies:
                if low_hp_monster:
                    if i_monster.get_hp() < low_hp_monster.get_hp():
                        low_hp_monster = i_monster
                else:
                    low_hp_monster = i_monster
            self.attack(low_hp_monster)
