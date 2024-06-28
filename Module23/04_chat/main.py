# TODO здесь писать код
import os


def chat_history(some_chat):
    with open(some_chat, 'r', encoding='utf-8') as chat:
        for message in chat:
            print(message, end='')


def enter_message(some_user, some_chat):
    message = input('Введите сообщение:')
    with open(some_chat, 'a', encoding='utf-8') as chat:
        chat.write(some_user + ': ' + message + '\n')


chat_name = os.path.join('some_chat.txt')

user = input('Введите имя пользователя: ')

while True:
    try:
        print('Введите действие: \n1 - текущий текст чата\n2 - Отправить сообщение')
        some_action = int(input())
        if some_action == 1:
            chat_history(chat_name)
        elif some_action == 2:
            enter_message(user, chat_name)
        else:
            raise ValueError

    except FileNotFoundError:
        print('Беседа ещё не создана!')
    except (ValueError, TypeError):
        print('Введено некорректное значение!')
    except Exception as exc:
        print(type(exc), exc)
        print('Неожиданная ошибка!')
