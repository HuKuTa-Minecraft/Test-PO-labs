import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time

API_URL = "https://petfriends.skillfactory.ru/api"
EMAIL = "negativ172@gmail.com"
PASSWORD = "76543210"


def login(driver):
    driver.get("https://petfriends.skillfactory.ru/login")
    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located((By.ID, "email"))).send_keys(EMAIL)
    driver.find_element(By.ID, "pass").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Ждём редиректа на all_pets
    wait.until(EC.url_contains("all_pets"))


# Тест 1: API - UI
def test_create_pet_api_then_ui(auth_key, driver):
    pet_data = {"name": "Buddy_API", 
                "animal_type": "dog", 
                "age": "4"}
    headers = {"auth_key": auth_key}

    #  1. Создаём питомца через API
    response = requests.post(f"{API_URL}/create_pet_simple", headers=headers, data=pet_data)
    assert response.status_code == 200, f"API создание питомца вернуло {response.status_code}"
    pet = response.json()

    #  2. Заходим в UI
    login(driver)
    driver.get("https://petfriends.skillfactory.ru/my_pets")

    # 3. Ждём таблицу питомцев
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))

    page = driver.page_source

    # 4. Проверка
    assert pet["name"] in page
    assert pet["animal_type"] in page
    assert pet["age"] in page



# Тест 2: UI - API
def test_create_pet_ui_then_api(auth_key, driver):
    name = "UI_Pet"
    animal = "cat"
    age = "5"

    login(driver)
    driver.get("https://petfriends.skillfactory.ru/my_pets")

    #  1. Открываем "Добавить питомца"
    add_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-outline-success[data-toggle='modal']"))
    )
    add_button.click()

    #  2. Ждём форму
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "name")))

    # 3. Заполняем форму
    driver.find_element(By.ID, "name").send_keys(name)
    driver.find_element(By.ID, "animal_type").send_keys(animal)
    driver.find_element(By.ID, "age").send_keys(age)

    # 4. Отправляем форму
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-success"))
    )
    submit_button.click()

    #  5. Проверяем через API
    headers = {"auth_key": auth_key}
    response = requests.get(f"{API_URL}/pets", headers=headers)
    assert response.status_code == 200, f"API вернул {response.status_code}"
    pets = response.json()["pets"]

    # Ищем питомца в списке
    match = next((p for p in pets if p["name"] == name), None)
    assert match is not None, "Питомец не найден в API"
    assert match["animal_type"] == animal
    assert match["age"] == age



# Тест 3: Изменение возраста через API

def test_update_pet_age_api_then_ui(auth_key, driver):
    headers = {"auth_key": auth_key}

    #  1. Создаём питомца через API 
    pet_data = {"name": "AgeTest", "animal_type": "dog", "age": "2"}
    create = requests.post(f"{API_URL}/create_pet_simple", headers=headers, data=pet_data)
    assert create.status_code == 200
    pet = create.json()
    pet_id = pet["id"]

    #  2. Меняем возраст
    new_age = "10"
    update_data = {"name": pet["name"], "animal_type": pet["animal_type"], "age": new_age}
    update = requests.put(f"{API_URL}/pets/{pet_id}", headers=headers, data=update_data)
    assert update.status_code == 200

    #  3. Проверяем
    login(driver)
    driver.get("https://petfriends.skillfactory.ru/my_pets")

    # Ждем, пока таблица с питомцами и хотя бы одна строка появятся
    table_rows = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table tbody tr"))
    )
    assert len(table_rows) > 0, "На странице нет питомцев!"

    # Ищем строку питомца по имени
    pet_row = None
    for row in table_rows:
        if pet["name"] in row.text:
            pet_row = row
            break

    assert pet_row is not None, "Питомец не найден в UI"
    assert new_age in pet_row.text, f"Возраст питомца не обновился, ожидали {new_age}"


