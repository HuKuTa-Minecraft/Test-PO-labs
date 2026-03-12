from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 10)

try:
    # 1. Открываем локальный HTML-файл
    file_path = "file://" + os.path.abspath("shop.html")
    driver.get(file_path)
    time.sleep(2)

    # 2. Находим поле поиска (ID)
    search_input = wait.until(EC.presence_of_element_located((By.ID, "search")))
    search_input.send_keys("Наушники")
    time.sleep(1)

    # 3. Нажимаем кнопку Search (ID)
    search_button = driver.find_element(By.ID, "search_btn")
    search_button.click()
    time.sleep(1)

    # 4. Проверяем, что появился товар
    product = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product_name")))
    assert product.text == "Наушники"
    print("Товар найден")

    # 5. Добавляем товар в корзину
    add_button = driver.find_element(By.CLASS_NAME, "add_to_cart")
    add_button.click()
    time.sleep(2)

    # 6. Проверяем корзину
    cart_item = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_item")))
    assert cart_item.text == "Наушники"
    print("Товар добавлен в корзину")

finally:
    time.sleep(3)
    driver.quit()