# TODO здесь писать код
def count_uppercase_lowercase(text_f):
    uppercase_f = 0
    lowercase_f = 0
    for sym in text_f:
        if sym.isupper():
            uppercase_f += 1
        elif sym.islower():
            lowercase_f += 1
    return uppercase_f, lowercase_f


# Пример использования:
text = input("Введите строку для анализа: ")
uppercase, lowercase = count_uppercase_lowercase(text)
print("Количество заглавных букв:", uppercase)
print("Количество строчных букв:", lowercase)
