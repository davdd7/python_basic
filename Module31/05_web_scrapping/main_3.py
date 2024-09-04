from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Укажите путь к вашему ChromeDriver
driver_path = r'*Здесь удалил путь*\Downloads\chromedriver_win32\chromedriver.exe'

# Создайте экземпляр веб-драйвера
driver = webdriver.Chrome()

# Перейдите на нужную страницу
driver.get('https://www.columbia.edu/~fdc/sample.html')  # Замените на нужный URL

# Подождите, пока страница загрузится и JavaScript выполнится
time.sleep(5)  # Настройте время ожидания по вашему усмотрению

# Найдите все элементы h3
h3_elements = driver.find_elements(By.TAG_NAME, 'h3')

# Извлеките текст из каждого найденного элемента
with open('h3_elem_main3.html', 'w') as file:
    for i_elem in h3_elements:
        file.write(i_elem.text + '\n')

# Закройте драйвер
driver.quit()

# new_response = requests.get('https://www.columbia.edu/~fdc/sample.html')
# clean_resp = json.loads(new_response.text)
#
# with open('html_with_json.json', 'w', encoding='utf-8') as file:
#     json.dump(clean_resp, file, indent=2)
