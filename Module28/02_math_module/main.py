# TODO здесь писать код
import math


class MyMath:
    """Класс для использования в качестве математического метода

    Attributes:
        pi: float
            Значение pi, подключаемое из модуля math

    Methods:
        circle_len -> float:
            возвращает длину окружности
        circle_sq -> float:
            возвращает площадь окружности
        cube_volume -> float:
            возвращает объем куба
        sph_surface -> float:
            Возвращает площадь сферы


    """
    pi = math.pi

    @classmethod
    def circle_len(cls, radius: float) -> float:
        """Рассчитывает длину окружности

        Params:
            radius: float
                радиус окружности
        """
        return round((cls.pi * 2 * radius), 2)

    @classmethod
    def circle_sq(cls, radius: float) -> float:
        """
        Рассчитывает площадь окружности

            Params:
                radius: float
                    радиус окружности
        """
        return round((cls.pi * radius ** 2), 2)

    @classmethod
    def cube_volume(cls, side: float) -> float:
        """
        Рассчитывает объем куба

            Params:
                side: float
                    сторона куба
        """
        return round(side ** 3, 2)

    @classmethod
    def sph_surface(cls, radius):
        """
        Рассчитывает площадь сферы

            Params:
                radius: float
                    радиус сферы
        """
        return round((cls.pi * 4 * radius ** 2), 2)


res_1 = MyMath.circle_len(radius=5)
res_2 = MyMath.circle_sq(radius=6)
print(res_1)
print(res_2)
