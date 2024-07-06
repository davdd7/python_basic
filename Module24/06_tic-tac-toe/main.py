# TODO здесь писать код
import random


# 1. Класс, который будет описывать одну клетку поля:
class Cell:

    def __init__(self, number):
        self.number = number
        self.empty = True
    #  Клетка, у которой есть значения
    #   - занята она или нет
    #   - номер клетки
    pass


# 2. Класс, который будет описывать поле игры.
class Board:
    def __init__(self):
        self.board = [Cell(num) for num in range(1, 10)]
    #  Класс поля, который создаёт у себя экземпляры клетки
    pass


# 3. Класс, который описывает поведение игрока:
class Player:
    def __init__(self, name):
        self.name = name

    def cell_choice(self, board, mark):
        try:
            choice = int(input('Введите номер клетки для хода от 1 до 9: '))

            if choice < 1 or choice > 9:
                print('Некорректный ввод! Попробуйте ещё')
                self.cell_choice(board, mark)
            else:
                if board[choice - 1].empty:
                    print('Вы сделали ход!')
                    board[choice - 1].empty = False
                    board[choice - 1].number = mark

                    return choice
                else:
                    print('Клетка уже занята. Попробуйте снова!')
                    self.cell_choice(board, mark)
        except ValueError:
            print('Некорректный ввод! Повторите')
            self.cell_choice(board, mark)


# 4. Класс, который управляет ходом игры:
class Game:

    win_choices = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 4, 7], [2, 5, 8], [3, 6, 9], [1, 5, 9], [3, 5, 7]]

    def __init__(self, players):
        self.state = ['Начата', 'Завершена']
        self.players = players
        self.start_player = random.choice(players)
        self.board = Board()
        self.player_1_choices = list()
        self.player_2_choices = list()
        self.player_1_wins = 0
        self.player_2_wins = 0

    def move(self):
        if self.start_player == self.players[0]:
            print('Ход игрока {}'.format(self.players[0].name))
            self.player_1_choices.append(self.players[0].cell_choice(self.board.board, 'X'))
            self.start_player = self.players[1]
            for i in self.win_choices:
                count = 0
                for j in i:
                    if j in self.player_1_choices:
                        count += 1
                if count == 3:
                    self.player_1_choices.clear()
                    self.player_2_choices.clear()
                    self.player_1_wins += 1
                    print(f'Победил игрок {self.players[0].name}')
                    return True
        else:
            print('Ход игрока {}'.format(self.players[1].name))
            self.player_2_choices.append(self.players[1].cell_choice(self.board.board, 'O'))
            self.start_player = self.players[0]
            for i in self.win_choices:
                count = 0
                for j in i:
                    if j in self.player_2_choices:
                        count += 1
                if count == 3:
                    self.player_1_choices.clear()
                    self.player_2_choices.clear()
                    self.player_2_wins += 1
                    print(f'Победил игрок {self.players[1].name}')
                    return True

    def game(self):

        self.board = Board()
        count = 0
        while count < 9:
            for index, symb in enumerate(self.board.board):
                if index == 3 or index == 6:
                    print(f'\n{symb.number} ', end='')
                else:
                    print(symb.number, end=' ')
            print()
            print()
            count += 1

            if self.move():
                break
            else:
                if count == 9:
                    print('\nНичья!')

    def start_game(self):
        while True:
            self.game()
            print('Текущий счёт игроков:\nИгрок 1 - {}\nИгрок 2 - {}'.
                  format(self.player_1_wins, self.player_2_wins))
            print('\nХотите повторить? да или нет')
            user_choice = input('Введите: ')
            if user_choice.lower() == 'да':
                self.start_game()
            else:
                break


name_1 = input('Введите имя 1-го игрока: ')
name_2 = input('Введите имя 2-го игрока: ')

new_game = Game([Player(name_1), Player(name_2)])
new_game.start_game()
