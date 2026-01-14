from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
yandex_path = r"C:\Program Files\Yandex\YandexBrowser\Application\browser.exe"
driver_path = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
options = Options()
options.binary_location = yandex_path
driver = webdriver.Chrome(executable_path=driver_path, options=options)
driver.get("https://www.google.com")
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenuim для новичков")
search_box.send_keys(Keys.RETURN)
time.sleep(30)
driver.quit()