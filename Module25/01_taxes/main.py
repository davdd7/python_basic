# TODO здесь писать код

def have_property(some_prop):
    """
    Получение информации о наличии имущества

    :param some_prop: имущество
    :type some_prop: str

    """
    try:
        answer = input('\nЕсть ли у вас {some_prop}? '.format(some_prop=some_prop))
        if answer.lower() == 'да':
            return True
        elif answer.lower() == 'нет':
            return False
        else:
            print('Ошибка! Ответ может быть "да" или "нет"! Повторите ввод!')
            have_property(some_prop)

    except Exception as exc:
        print('Ошибка!\n', exc, '\nПовторите ввод!')
        have_property(some_prop)


class Property:
    """
    Базовый класс или свойство, которое общее для всех объектов имущества

    :arg worth: Стоимость имущества
    """
    def __init__(self, worth):
        self.worth = worth

    def get_tax(self):
        """
        Геттер для получения суммы налога

        :return: worth / n
        :rtype: float
        """
        print('Расчёт налога')
        return self.worth / 1000


class Apartment(Property):
    """
    Квартира. Родитель: Property

    :arg worth: Стоимость имущества
    """
    def __init__(self, worth):
        super().__init__(worth)

    def get_tax(self):
        """
        Геттер для получения суммы налога

        :return: worth / n
        :rtype: float
        """
        return self.worth / 1000


class Car(Property):
    """
    Машина. Родитель: Property

    :arg worth: Стоимость имущества
    """

    def __init__(self, worth):
        super().__init__(worth)

    def get_tax(self):
        """
        Геттер для получения суммы налога

        :return: worth / n
        :rtype: float
        """
        return self.worth / 200


class CountryHouse(Property):
    """
    Загородный дом. Родитель: Property

    :arg worth: Стоимость имущества
    """

    def __init__(self, worth):
        super().__init__(worth)

    def get_tax(self):
        """
        Геттер для получения суммы налога

        :return: worth / n
        :rtype: float
        """
        return self.worth / 200


while True:
    """
    Основной код программы
    
    Params:
        user: Имя пользователя
        property_list: Список для работы с имуществом
        new_dict: Словарь для сохранения стоимости налога на имущество
        users_dict: Словарь для сохранения отдельного пользователя с налогом на имущество 
                    (можно вынести за пределы для сохранения каждого пользователя)
        money: Запрашивает количество денег пользователя
        full_tax: Считает полную стоимость налога на имущество пользователя
        
    """

    user = input('Введите Ваше имя: ')

    property_list = ['Квартира', 'Автомобиль', 'Загородный дом']
    new_dict = dict()
    users_dict = dict()

    for ind, value in enumerate(property_list):
        if have_property(value):
            while True:
                try:
                    cost = int(input('Укажите стоимость {}: '.format(value)))
                    break
                except ValueError:
                    print('Ошибка! Ввод должен быть целочисленным!')
            if ind == 0:
                new_dict[value] = Apartment(cost).get_tax()
            elif ind == 1:
                new_dict[value] = Car(cost).get_tax()
            elif ind == 2:
                new_dict[value] = CountryHouse(cost).get_tax()
        else:
            new_dict[value] = 0

    users_dict[user] = new_dict
    money = int(input('Сколько у Вас денег, {}?: '.format(user)))
    full_tax = 0
    for key, ite in users_dict[user].items():
        full_tax += round(ite, 2)
    print('Общий налог составляет:', full_tax)
    print(users_dict)

    if money >= full_tax:
        print('\n{}, Вы можете оплатить налог на имущество!'.format(user))
    else:
        print('У вас не хватает ещё {} денег!'.format(round(full_tax - money, 2)))
