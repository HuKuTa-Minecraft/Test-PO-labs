import pytest
from api import PetFriendsAPI

BASE_URL = "https://petfriends.skillfactory.ru"
EMAIL = "negativ172@gmail.com"        
PASSWORD = "76543210"          


@pytest.fixture(scope="session")
def api():
    return PetFriendsAPI(BASE_URL)


@pytest.fixture(scope="session")
def auth_key(api):
    response = api.get_api_key(EMAIL, PASSWORD)
    assert response.status_code == 200
    assert "key" in response.json()
    return response.json()["key"]


# 1–5 Авторизация и получение питомцев

def test_get_api_key_valid(api):
    response = api.get_api_key(EMAIL, PASSWORD)
    assert response.status_code == 200
    assert "key" in response.json()


def test_get_all_pets(auth_key, api):
    response = api.get_pets(auth_key)
    assert response.status_code == 200
    assert "pets" in response.json()


def test_get_my_pets(auth_key, api):
    response = api.get_pets(auth_key, filter="my_pets")
    assert response.status_code == 200


def test_get_pets_invalid_key(api):
    response = api.get_pets("invalid_key")
    assert response.status_code == 403


def test_get_pets_empty_key(api):
    response = api.get_pets("")
    assert response.status_code == 403


# 6–10 Добавление питомца

def test_add_pet_valid(auth_key, api):
    response = api.add_pet(auth_key, "Barsik", "cat", "3")
    assert response.status_code == 200


def test_add_pet_empty_name(auth_key, api):
    response = api.add_pet(auth_key, "", "cat", "3")
    assert response.status_code in (200, 400)


def test_add_pet_negative_age(auth_key, api):
    response = api.add_pet(auth_key, "Bob", "dog", "-1")
    assert response.status_code in (200, 400)


def test_add_pet_long_name(auth_key, api):
    response = api.add_pet(auth_key, "A" * 255, "dog", "2")
    assert response.status_code == 200


def test_add_pet_no_auth(api):
    response = api.add_pet("", "Ghost", "cat", "2")
    assert response.status_code == 403


# 11–15 Удаление питомца

def test_delete_pet(auth_key, api):
    pets = api.get_pets(auth_key, "my_pets").json()["pets"]
    if pets:
        pet_id = pets[0]["id"]
        response = api.delete_pet(auth_key, pet_id)
        assert response.status_code == 200


def test_delete_pet_invalid_id(auth_key, api):
    response = api.delete_pet(auth_key, "invalid_id")
    assert response.status_code == 200


def test_delete_pet_no_auth(api):
    response = api.delete_pet("", "123")
    assert response.status_code == 403


def test_delete_pet_twice(auth_key, api):
    pets = api.get_pets(auth_key, "my_pets").json()["pets"]
    if pets:
        pet_id = pets[0]["id"]
        first = api.delete_pet(auth_key, pet_id)
        assert first.status_code == 200

        second = api.delete_pet(auth_key, pet_id)
        assert second.status_code == 200



def test_delete_pet_other_user(auth_key, api):
    response = api.delete_pet(auth_key, "999999")
    assert response.status_code == 200


# 16–20 Граничные и ошибочные случаи 

def test_add_pet_zero_age(auth_key, api):
    response = api.add_pet(auth_key, "Zero", "cat", "0")
    assert response.status_code == 200


def test_add_pet_big_age(auth_key, api):
    response = api.add_pet(auth_key, "Old", "turtle", "1000")
    assert response.status_code == 200


def test_get_pets_wrong_filter(auth_key, api):
    response = api.get_pets(auth_key, filter="unknown")
    assert response.status_code == 500


def test_auth_wrong_password(api):
    response = api.get_api_key(EMAIL, "wrong_password")
    assert response.status_code == 403


def test_server_response(auth_key, api):
    response = api.get_pets(auth_key)
    assert response.status_code == 200

def test_add_pet_with_photo(auth_key, api):
    with open("images/cat.jpg", "rb") as photo:
        response = api.add_pet_with_photo(
            auth_key=auth_key,
            name="Барсик",
            animal_type="Кот",
            age=3,
            pet_photo=photo
        )

    assert response.status_code == 200
    assert response.json()["name"] == "Барсик"