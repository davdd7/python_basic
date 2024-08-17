# TODO здесь писать код


class NumSquares:
    def __init__(self, number):
        self.number = number
        self.start_num = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.start_num < self.number:
            self.start_num += 1
            return self.start_num ** 2
        else:
            raise StopIteration


def num_squares(max_number):
    for i_num in range(1, max_number + 1):

        yield i_num ** 2


var_1 = NumSquares(5)
print('Вариант №1:', type(var_1))
for i in var_1:
    print(i, end=' ')

var_2 = num_squares(7)
print('\nВариант №2:', type(var_2))
for i in var_2:
    print(i, end=' ')

var_3 = (x ** 2 for x in range(1, 9))
print('\nВариант №3:', type(var_3))
try:
    while True:
        a = next(var_3)
        print(a, end=' ')
except StopIteration:
    print('Квадраты кончились')
