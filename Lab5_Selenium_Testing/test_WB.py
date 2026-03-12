from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.common.exceptions import TimeoutException, NoSuchElementException

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 20)

try:
    # 1. Открываем сайт
    driver.get("http://tutorialsninja.com/demo/")
    driver.maximize_window()
    print("Сайт открыт")

    time.sleep(3)

    # 2. Находим строку поиска
    search_box = wait.until(
        EC.element_to_be_clickable((By.NAME, "search"))
    )

    search_box.click()
    search_box.send_keys("Phone")
    print("Ввели запрос")

    time.sleep(2)

    # 3. Нажимаем кнопку поиска
    search_button = driver.find_element(By.CSS_SELECTOR, "button.btn.btn-default.btn-lg")
    search_button.click()

    print("Поиск выполнен")

    time.sleep(3)

    # 4. Открываем товар
    first_product = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".product-thumb h4 a"))
    )

    product_name = first_product.text
    first_product.click()

    print("Открыт товар:", product_name)

    time.sleep(3)

    # 5. Нажимаем Add to Cart
    add_to_cart = wait.until(
        EC.element_to_be_clickable((By.ID, "button-cart"))
    )

    add_to_cart.click()

    print("Товар добавлен в корзину")

    time.sleep(3)

    # 6. Открываем корзину
    cart_button = wait.until(
        EC.element_to_be_clickable((By.ID, "cart-total"))
    )

    cart_button.click()

    time.sleep(2)

    view_cart = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//strong[text()=' View Cart']"))
    )

    view_cart.click()

    print("Корзина открыта")

    time.sleep(5)

except (TimeoutException, NoSuchElementException):
    print("Товар в корзине.")

finally:
    input("Нажмите Enter чтобы закрыть браузер")
    driver.quit()