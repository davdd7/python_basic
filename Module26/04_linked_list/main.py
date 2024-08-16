# TODO здесь писать код

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    # def __str__(self):
    #     return str(self.data)


class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        display = '['
        cur_node = self.head
        while cur_node:
            display += (' ' + str(cur_node.data))
            cur_node = cur_node.next

        display += ' ]'
        return display

    def __iter__(self):
        self.current = self.head
        return self

    def __next__(self):
        if self.current:
            data = self.current.data
            self.current = self.current.next
            return data
        else:
            raise StopIteration

    def length(self):
        list_length = 0
        cur_node = self.head
        while cur_node:
            list_length += 1
            cur_node = cur_node.next
        return list_length

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def get_data(self, some_index: int):
        cur_node = self.head
        if cur_node:
            if some_index >= self.length() or some_index < 0:
                print('Укажите число от 0 до {}'.format(self.length() - 1))
                return
            else:
                start_index = 0
                while start_index < some_index:
                    cur_node = cur_node.next
                    start_index += 1
                return cur_node.data
        else:
            print('База пуста')

    def remove(self, some_index):
        previous_node = self.head
        cur_node = previous_node

        if self.head:
            if some_index >= self.length() or some_index < 0:
                print('Укажите число от 0 до {}'.format(self.length() - 1))
                return
            else:
                start_index = 0
                if some_index == 0:
                    self.head = self.head.next
                    return
                while start_index < some_index:
                    previous_node, cur_node = cur_node, cur_node.next
                    start_index += 1

                previous_node.next = cur_node.next
        else:
            print('База пуста')


some_list = LinkedList()
print('Нет элементов:')
for i in some_list:
    print(i)

print('\nдобавляем элементы:')
some_list.append(1)
some_list.append(2)
some_list.append(3)
some_list.append(8)
some_list.append(3)

for i in some_list:
    print(i)


print('Длина списка:', some_list.length())

print('Четвёртое значение:', some_list.get_data(3))

some_list.append(44)
some_list.append(21)
some_list.append(3)

print('Шестое значение:', some_list.get_data(5))

some_list.remove(5)
some_list.remove(0)
some_list.remove(2)
some_list.remove(0)

for i in some_list:
    print(i)

print(some_list)
