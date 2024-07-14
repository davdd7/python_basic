# TODO здесь писать код


class Matrix:
    def __init__(self, j_line, i_column):
        self.i_column = i_column
        self.j_line = j_line
        self.data = list()

    def __str__(self):
        a = ''
        for i, line in enumerate(self.data):
            for j, num in enumerate(line):
                a += str(num) + '\t'
            a += '\n'

        return a

    def add(self, other):
        if self.i_column == other.i_column and self.j_line == other.j_line:
            new_matrix = []
            for i_col, i_val in enumerate(self.data):
                new_line = []
                for j_lin, num_lin in enumerate(i_val):
                    new_line.append(num_lin + other.data[i_col][j_lin])
                new_matrix.append(new_line)
            new_matr_obj = Matrix(self.i_column, self.j_line)
            new_matr_obj.data = new_matrix.copy()
            return new_matr_obj

    def subtract(self, other):
        if self.i_column == other.i_column and self.j_line == other.j_line:
            new_matrix = []
            for i_col, i_val in enumerate(self.data):
                new_line = []
                for j_lin, num_lin in enumerate(i_val):
                    new_line.append(num_lin - other.data[i_col][j_lin])
                new_matrix.append(new_line)
            new_matr_obj = Matrix(self.i_column, self.j_line)
            new_matr_obj.data = new_matrix.copy()
            return new_matr_obj

    def multiply(self, other):
        if self.i_column == other.j_line:
            new_matrix = []
            for i_col, i_val in enumerate(self.data):
                new_line = []
                for j_lin in range(self.j_line):
                    new_number = 0
                    for index, value in enumerate(i_val):
                        new_number += value * other.data[index][j_lin]
                    new_line.append(new_number)
                new_matrix.append(new_line)
            new_matr_obj = Matrix(self.j_line, self.j_line)
            new_matr_obj.data = new_matrix.copy()
            return new_matr_obj

    def transpose(self):
        new_matrix = []
        for i_col in range(self.i_column):
            new_line = []
            for j_lin in range(self.j_line):
                new_line.append(self.data[j_lin][i_col])

            new_matrix.append(new_line)
        new_matr_obj = Matrix(self.j_line, self.j_line)
        new_matr_obj.data = new_matrix.copy()
        return new_matr_obj


# Примеры работы с классом:

# Создание экземпляров класса Matrix
m1 = Matrix(2, 3)
m1.data = [[1, 2, 3], [4, 5, 6]]

m2 = Matrix(2, 3)
m2.data = [[7, 8, 9], [10, 11, 12]]

# Тестирование операций
print("Матрица 1:")
print(m1)

print("Матрица 2:")
print(m2)

print("Сложение матриц:")
print(m1.add(m2))

print("Вычитание матриц:")
print(m1.subtract(m2))

m3 = Matrix(3, 2)
m3.data = [[1, 2], [3, 4], [5, 6]]

print("Умножение матриц:")
print(m1.multiply(m3))

print("Транспонирование матрицы 1:")
print(m1.transpose())
