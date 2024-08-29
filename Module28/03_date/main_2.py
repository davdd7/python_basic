# Попробую написать без datetime

class Date:
    """
    Класс для работы с датами

    Attrs:
        month_days:
            количество дней в месяце

    """
    month_days: dict[int, int] = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31,
                                  6: 30, 7: 31, 8: 31, 9: 30, 10: 31,
                                  11: 30, 12: 31}

    @classmethod
    def __check_date(cls, some_date: str) -> tuple:     # Формат дд-мм-гггг
        """
        Метод проверки даты.
        P.S. Я очень круто удивился, когда добавил "__" и увидел, что к нему нельзя обращаться.
        Создал приватным. Это круто!

        Атрибуты:
            some_date: str
                Получаемая строка для конвертации и проверки данных
            error_day:
                Ошибка при некорректном количестве дней
            error_month:
                Ошибка при некорректном количестве месяцев
            error_date:
                Ошибка при общем некорректном вводе данных

        RETURN:
            tuple (day, month, year)

        """

        error_day = TypeError('Неправильный формат! Нет такого количества дней!')
        error_month = TypeError('Неправильный формат! Нет такого месяца!')
        error_date = TypeError('Формат ввода должен состоять из 10 символов! "дд-мм-гггг"')

        # Проверяю вводимую длину списка и присваиваю значения переменным

        if len(some_date) != 10:
            raise error_date
        else:

            new_list = some_date.split('-')
            if len(new_list) != 3:
                raise error_date
            else:

                day = new_list[0]
                month = new_list[1]
                year = new_list[2]
                del new_list

                if ((len(day) != 2 and not day.isnumeric())
                        or (len(month) != 2 and not month.isnumeric())
                        or (len(year) != 4 and not year.isnumeric())):
                    raise error_date
                else:
                    # Проверяю даты таким образом, чтобы они совпадали с
                    # календарными и не выходили за рамки 3000 лет

                    if 0 <= int(year) <= 3000:
                        # Проверяем год

                        if 1 <= int(month) <= 12:
                            # проверяем месяц

                            if int(month) == 2:
                                # если февраль, то проверяем год (високосный или нет)
                                if int(year) % 4 == 0:
                                    if 1 <= int(day) <= 29:
                                        return day, month, year
                                    else:
                                        raise TypeError('Ошибка! В этом году в феврале 29 дней!')
                                else:
                                    if 1 <= int(day) <= 28:
                                        return day, month, year
                                    else:
                                        raise error_day

                            else:
                                if 1 <= int(day) <= cls.month_days[int(month)]:
                                    return day, month, year
                                else:
                                    raise error_day

                        else:
                            raise error_month

                    else:
                        raise TypeError('Введите год с нулевой н.э. до 3000')

                    # ПОСЛЕ ТАКОГО КОЛИЧЕСТВА if-else ХОЧЕТСЯ ЧТО-НИБУДЬ
                    # ПРОЩЕ. МОЖЕТ КЕЙСЫ

    @classmethod
    def from_string(cls, some_date) -> str:
        """
        Метод для превращения ввода в читабельное инфо. (конвертация)

        Attrs:
            some_date: str
                Получаемая на конвертацию дата

        RETURN:
            str

        """
        try:
            day, month, year = (cls.__check_date(some_date))

            return 'DAY: {}\t    MONTH: {}\t    YEAR: {}'.format(day, month, year)
        except Exception as exc:
            print(exc)

    @classmethod
    def is_date_valid(cls, some_date: str) -> bool:
        """
        Проверка даты на существование

        Attrs:
            some_date: str
                Вводимая для конвертации дата

        RETURN:
            bool
        """
        try:
            if cls.__check_date(some_date):
                return True
        except Exception as exc:
            print(exc)
            return False


date = Date.from_string('10-12-2077')
print(date)
print(Date.is_date_valid('10-12-2077'))
print(Date.is_date_valid('40-12-2077'))

# Кажется у меня получилось
