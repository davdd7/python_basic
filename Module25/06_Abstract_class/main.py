# TODO здесь писать код
from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Класс, описывающий свойства фигур (абстрактный класс)"""
    @abstractmethod
    def area(self):
        """ Метод для вычисления площади """
        pass


class Circle(Shape):
    """Класс круг

    :arg radius: радиус окружности
    """

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Площадь круга

        :return возвращает площадь
        :rtype float
        """
        return round(math.pi * self.radius ** 2, 2)


class Rectangle(Shape):
    """Класс прямоугольник

    Args:
         length (float): длина прямоугольника
         width (float): ширина прямоугольника
    """

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        """Площадь прямоугольника

        :return возвращает площадь
        :rtype float
        """
        return round(self.length * self.width, 2)


class Triangle(Shape):
    """Класс треугольник

    Args:
         height (float): высота треугольник
         height_side (float): сторона, к которой проведена высота
    """
    def __init__(self, height, height_side):
        self.height = height
        self.height_side = height_side

    def area(self):
        return round(self.height_side * self.height / 2)


# Примеры работы с классом:
# Создание экземпляров классов
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 8)

# Вычисление площади фигур
circle_area = circle.area()
rectangle_area = rectangle.area()
triangle_area = triangle.area()

# Вывод результатов
print("Площадь круга:", circle_area)
print("Площадь прямоугольника:", rectangle_area)
print("Площадь треугольника:", triangle_area)
