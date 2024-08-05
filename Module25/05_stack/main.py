# TODO здесь писать код


class QueueLifo:
    """Класс очереди

    __some_list: список очереди
    """
    __some_list = []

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


class TaskManager:
    """
    Список дел

    __task_dict: список дел
    """

    __task_dict = {}

    def new_task(self, some_task, number):
        """
        Добавление новой задачи

        :param some_task: название задачи
        :param number: приоритет

        """
        flag = True
        for i, val in self.__task_dict.items():
            if some_task in val:
                print('Такая задача уже стоит по приоритету {}'.format(i))
                flag = False
        if flag:
            if number in self.__task_dict:
                self.__task_dict[number].append(some_task)
            else:
                self.__task_dict[number] = [some_task]

    def delete_task(self, some_task):
        """
        Удаление задачи

        :param some_task: задача

        """
        flag = True
        for i, val in self.__task_dict.items():
            if some_task in val:
                val.remove(some_task)
                flag = False
        if flag:
            print('Такой задачи нет в списке')

    def __str__(self):
        """
        Список дел
        :return: список дел
        :rtype: str
        """
        str_task_list = ''
        for i, val in sorted(self.__task_dict.items()):
            str_task_list += str(i) + ' '

            for i_value in val:
                str_task_list += str(i_value) + '; '

            str_task_list += '\n'
        return str_task_list
    pass


some_stack = QueueLifo()

some_stack.add_one(1)
some_stack.add_one('njh')
some_stack.add_one(13)
print(some_stack.get_list())
some_stack.get_one()
print(some_stack.get_list())

manager = TaskManager()
manager.new_task("сделать уборку", 4)
manager.new_task("помыть посуду", 4)
manager.new_task("отдохнуть", 1)
manager.new_task("отдохнуть", 2)
manager.delete_task("поесть")
manager.new_task("поесть", 2)

manager.new_task("сдать дз", 2)
print(manager)
manager.delete_task("поесть")
print(manager)
