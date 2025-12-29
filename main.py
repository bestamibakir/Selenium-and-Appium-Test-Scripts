from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import random

driver = webdriver.Chrome()

driver.get("https://www.google.com")

arama_kutusu = driver.find_element(By.NAME, "q")

mesaj = "Selenium nedir ?"

for harf in mesaj:
    arama_kutusu.send_keys(harf)
    time.sleep(random.uniform(0.1, 0.4))

arama_kutusu.send_keys(Keys.ENTER)

time.sleep(5)