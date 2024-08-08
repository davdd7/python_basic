# TODO здесь писать код


class Stack:
    """Класс очереди

    __some_list: список очереди
    """
    def __init__(self):
        self.__some_list = list()

    def add_one(self, some_one):
        """Добавление в стак

        :arg some_one: что-то для добавления
        """
        self.__some_list.append(some_one)

    def get_one(self):
        """
        Удаление из стака

        :return: Возвращает последнее добавление

        """
        return self.__some_list.pop()

    def get_list(self):
        """
        Геттер для выгрузки списка

        :return: список (стек задач)
        """
        return self.__some_list

    def __str__(self):
        return '; '.join(self.__some_list)


class TaskManager:
    """
    Список дел

    __task_dict: список дел
    """
    def __init__(self):
        self.__task_dict = dict()

    def new_task(self, some_task, number):
        """
        Добавление новой задачи

        :param some_task: название задачи
        :param number: приоритет

        """
        flag = True
        for i, val in self.__task_dict.items():
            if some_task in val.get_list():
                print('Такая задача уже стоит по приоритету {}'.format(i))
                flag = False
        if flag:
            if number in self.__task_dict:
                self.__task_dict[number].add_one(some_task)
            else:
                self.__task_dict[number] = Stack()
                self.__task_dict[number].add_one(some_task)

    def delete_task(self, some_task):
        """
        Удаление задачи

        :param some_task: задача

        """
        flag = True
        for i, val in self.__task_dict.items():
            if some_task in val.get_list():
                val.get_list().remove(some_task)
                flag = False
        if flag:
            print('Такой задачи нет в списке')

    def do_task(self):
        if self.__task_dict:
            count = 0
            for i, val in sorted(self.__task_dict.items()):
                if self.__task_dict[i]:
                    if count > 0:
                        break
                    else:
                        count += 1
                        task = val.get_one()
                        print('Выполнена задача с приоритетом {}.\nЗадача: {}'
                              .format(i, task))
                        if len(val.get_list()) == 0:
                            del self.__task_dict[i]

        else:
            print('Задач нет!')

    def __str__(self):
        """
        Список дел
        :return: список дел
        :rtype: str
        """
        display = []
        if self.__task_dict:
            for i, val in sorted(self.__task_dict.items()):
                display.append('{} {}\n'.format(str(i), val))
        return ''.join(display)
    pass


some_stack = Stack()

some_stack.add_one(1)
some_stack.add_one('njh')
some_stack.add_one(13)
print(some_stack.get_list())
some_stack.get_one()
print(some_stack.get_list())

manager = TaskManager()
print('\nсписок дел:')
print(manager)
manager.do_task()
manager.new_task("сделать уборку", 4)
manager.new_task("помыть посуду", 4)
manager.new_task("отдохнуть", 1)
manager.new_task("отдохнуть", 2)
print('\nсписок дел:')
print(manager)
manager.delete_task("поесть")
manager.do_task()
manager.do_task()
manager.new_task("поесть", 2)

manager.new_task("сдать дз", 2)
print('\nсписок дел:')
print(manager)
manager.delete_task("поесть")
print('\nсписок дел:')
print(manager)
manager.do_task()
print('\nсписок дел:')
print(manager)
