# TODO здесь писать код
from bs4 import BeautifulSoup



# В данном случае запрос request.get заменен на загрузку сайта из файла html
with open('examples.html', 'r') as f:
    text = f.read()
# По итогу вы так же получаете код сайта в виде одной строки

bs_html = BeautifulSoup(text, 'html.parser')

headlines_3 = bs_html.find_all('h3', string=True)   # Не смог найти встроенного атрибута для получения текса
headlines_3_1 = [x.text for x in headlines_3]   # Второй способ получения списка текста
print(headlines_3_1)

# А код ниже выдаёт только первый найденный текст. Не понял, как им воспользоваться
# headlines_3_2 = bs_html.h3.string

# И вот первая идея, которую нашёл)
new_list = list()
for i, val in enumerate(headlines_3):

    new_list.append(val.text)

print(new_list)


