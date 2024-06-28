# TODO здесь писать код
import math


# Здесь создайте функцию get_sage_sqrt
def get_sage_sqrt(some_num):
    try:
        if float(some_num) and some_num != 0 and some_num != '0':
            if some_num < 0:
                raise ArithmeticError('Значение меньше нуля')
            return math.sqrt(some_num)
        if some_num == 0 or some_num == '0':
            return 0

    except ArithmeticError as exc:
        return 'Ошибка! ' + str(exc)
    except ValueError:
        return 'Ошибка! Значение не является числом!'

    except Exception as exc:
        return 'Неожиданная ошибка!' + str(type(exc)) + str(exc)


# Тестовые случаи
numbers = [16, 25, -9, 0, 4.5, "abc"]
for number in numbers:
    result = get_sage_sqrt(number)
    print(f"Квадратный корень numbers {number}: {result}")
