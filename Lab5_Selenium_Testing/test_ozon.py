from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    # 1. Открытие сайта
    driver.get("https://www.ozon.ru")
    driver.maximize_window()

    # 2. Поиск товара
    search_input = wait.until(
        EC.presence_of_element_located((By.NAME, "text"))
    )
    search_input.send_keys("наушники")
    search_input.send_keys(Keys.ENTER)

    # 3. Проверка результатов поиска
    products = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div[data-widget='searchResultsV2']"))
    )
    assert len(products) > 0, "Результаты поиска не найдены"

    # 4. Добавление товара в корзину
    add_to_cart_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'В корзину')]"))
    )
    add_to_cart_button.click()

    # 5. Переход в корзину
    cart_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='cart']"))
    )
    cart_button.click()

    # 6. Проверка наличия товара в корзине
    cart_item = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-widget='cartItem']"))
    )
    assert cart_item.is_displayed(), "Товар не найден в корзине"

    print("Тест успешно пройден")

finally:
    driver.quit()