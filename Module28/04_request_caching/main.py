# TODO здесь писать код
import time
from typing import Any


class LRUCache:
    """
    Класс для кэширования данных (сама база кеширования)

    Атрибуты:
        capacity: int
            количество данных, которые может поместиться в кэш
        time_dict: dict
            словарь для хранения данных от времени
    """
    def __init__(self, capacity: int) -> None:
        """
        Инициализатор класса
        """
        self.capacity = capacity
        self.time_dict = dict()

    def print_cache(self) -> None:
        """
        Функция для печати кешированных данных
        """
        print('LRUCache:')
        for i_keys, i_values in self.time_dict.items():
            for j_keys, j_values in i_values.items():
                print(f'{j_keys} : {j_values}')

    def get(self, key: Any) -> Any:
        """
        Функция для получения данных по геттеру и обновления кешированных данных


        Параметры:
            key: Any
                ключ, по которому достаются данные их кэша (лучше рандомить при большом объеме)

        RETURN:
            Any
        """
        time.sleep(0.000001)
        nt = time.time()
        for i_key, i_value in self.time_dict.items():
            if key in i_value:
                self.time_dict[nt] = self.time_dict.pop(i_key)
                return i_value[key]
        print('Такого ключа нет в кэше')
        return None

    @property
    def cache(self) -> Any:
        """
        Геттер для получения самого старого объекта. После его получения - сбрасывает время жизни.
        """
        time.sleep(0.000001)
        nt = time.time()
        max_dt = 0
        max_key = 0
        for i_key, i_value in self.time_dict.items():
            dt = nt - i_key
            if max_dt < dt:
                max_dt = dt
                max_key = i_key

        self.time_dict[nt] = self.time_dict.pop(max_key)
        return self.time_dict[nt]

    @cache.setter
    def cache(self, new_elem: tuple) -> None:
        """
        Сеттер для добавления нового кеша данных

        Params:
            new_elem: tuple
                Передаются ключ - значение

        """
        key, value = new_elem
        if len(self.time_dict) < self.capacity:
            time.sleep(0.000001)
            self.time_dict[time.time()] = {key: value}
        else:
            nt = time.time()
            max_dt = 0
            max_key = 0
            for i_key in self.time_dict.keys():
                dt = nt - i_key
                if max_dt < dt:
                    max_dt = dt
                    max_key = i_key
            self.time_dict.pop(max_key)
            time.sleep(0.000001)
            self.time_dict[time.time()] = {key: value}


# Создаем экземпляр класса LRU Cache с capacity = 3
cache = LRUCache(3)

# Добавляем элементы в кэш

cache.cache = ("key1", "value1")
cache.cache = ("key2", "value2")
cache.cache = ("key3", "value3")

# # Выводим текущий кэш
cache.print_cache()  # key1 : value1, key2 : value2, key3 : value3

# Получаем значение по ключу
print(cache.get("key2"))  # value2

# Добавляем новый элемент, превышающий лимит capacity
cache.cache = ("key4", "value4")

# Выводим обновленный кэш
cache.print_cache()  # key2 : value2, key3 : value3, key4 : value4
