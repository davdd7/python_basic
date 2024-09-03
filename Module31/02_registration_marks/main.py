# TODO здесь писать код
import re


numbers = 'А578ВЕ777 ОР233787 К901МН666 СТ46599 СНИ2929П777 666АМР666 Р467ВВ98'


if __name__ == '__main__':
    car_reg = r'\b[АВЕКМНОРСТУХ]\w{0}\d{3}[АВЕКМНОРСТУХ]\w{1}\d{2,3}'
    taxi_reg = r'\b[АВЕКМНОРСТУХ]\w{1}\d{4,5}'

    cars_nums = re.findall(car_reg, numbers)
    taxi_nums = re.findall(taxi_reg, numbers)

    print('Номера автомобилей:', cars_nums)

    print('Номера такси:', taxi_nums)
