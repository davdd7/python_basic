# TODO здесь писать код
# Я сначала написал main_2, а потом вернулся сюда) Поэтому часть кода просто скопировал)
# Здесь попробовал написать с модулем datetime

import datetime
from typing import Any


class Date:
    @classmethod
    def __check_date(cls, some_date: str) -> Any:
        """
        Полностью скопировал из main_2. Только заменил проверку на проверку из модуля datetime
        тем самым оставил только одну проверку на вводимую дату для передачи в datetime

        """

        error_date = TypeError('Формат ввода должен состоять из 10 символов! "дд-мм-гггг"')

        # Проверяется значение, передаваемое в модуль Date для конвертации
        # разделяется и направляется в datetime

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

                    try:
                        datetime.date.fromisoformat('{year}-{month}-{day}'.
                                                    format(year=year, month=month, day=day))
                        return day, month, year
                    except ValueError:
                        return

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

            return 'День: {}\t    Месяц: {}\t    Год: {}'.format(day, month, year)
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
            else:
                return False
        except Exception as exc:
            print(exc)
            return False


date = Date.from_string('10-12-2077')
print(date)
print(Date.is_date_valid('10-12-2077'))
print(Date.is_date_valid('40-12-2077'))
