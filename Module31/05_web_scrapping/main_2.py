import requests
from bs4 import BeautifulSoup


new_response = requests.get('https://www.columbia.edu/~fdc/sample.html')
# new_response = requests.get('https://sky.pro/media/kak-rabotat-s-modulem-re-v-python/')

soup = BeautifulSoup(new_response.text, 'html.parser')

for script_or_style in soup(['script', 'style']):
    script_or_style.decompose()

with open('downloaded_html.html', 'w', encoding='utf-8') as file:
    file.write(soup.prettify())

# bs_new_text = BeautifulSoup(new_text, 'html.parser')
#
# print(bs_new_text)
#
# new_bs_html = bs_new_text.find_all('h3')
# print(new_bs_html)

# headlines_3_new = new_bs_html.h3.string
# print(headlines_3_new)