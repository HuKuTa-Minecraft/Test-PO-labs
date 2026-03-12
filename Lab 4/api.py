import requests


class PetFriendsAPI:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def get_api_key(self, email: str, password: str):
        headers = {
            "email": email,
            "password": password
        }
        return requests.get(
            f"{self.base_url}/api/key",
            headers=headers,
            timeout=30
        )

    def get_pets(self, auth_key: str, filter: str = ""):
        headers = {"auth_key": auth_key}
        params = {"filter": filter}
        return requests.get(
            f"{self.base_url}/api/pets",
            headers=headers,
            params=params,
            timeout=30
        )

    def add_pet(self, auth_key: str, name: str, animal_type: str, age: str):
        headers = {"auth_key": auth_key}
        data = {
            "name": name,
            "animal_type": animal_type,
            "age": age
        }
        return requests.post(
            f"{self.base_url}/api/create_pet_simple",
            headers=headers,
            data=data,
            timeout=30
        )

    def delete_pet(self, auth_key: str, pet_id: str):
        headers = {"auth_key": auth_key}
        return requests.delete(
            f"{self.base_url}/api/pets/{pet_id}",
            headers=headers,
            timeout=30
        )
    
    def create_pet_simple(self, auth_key, name, animal_type, age):
        headers = {
            "auth_key": auth_key
        }
        data = {
            "name": name,
            "animal_type": animal_type,
            "age": age
        }

        response = requests.post(
            self.base_url + "/api/create_pet_simple",
            headers=headers,
            data=data
        )
        return response
    
    def add_pet_with_photo(self, auth_key, name, animal_type, age, pet_photo):
        headers = {
            "auth_key": auth_key
        }
        data = {
            "name": name,
            "animal_type": animal_type,
            "age": age
        }
        files = {
            "pet_photo": pet_photo
        }

        response = requests.post(
            self.base_url + "/api/pets",
            headers=headers,
            data=data,
            files=files
        )
        return response

    def set_pet_photo(self, auth_key, pet_id, pet_photo):
        headers = {
            "auth_key": auth_key
        }
        files = {
            "pet_photo": pet_photo
        }

        response = requests.post(
            self.base_url + f"/api/pets/set_photo/{pet_id}",
            headers=headers,
            files=files
        )
        return response
    
    def update_pet(self, auth_key, pet_id, name=None, animal_type=None, age=None):
        headers = {
            "auth_key": auth_key
        }
        data = {}

        if name is not None:
            data["name"] = name
        if animal_type is not None:
            data["animal_type"] = animal_type
        if age is not None:
            data["age"] = age

        response = requests.put(
            self.base_url + f"/api/pets/{pet_id}",
            headers=headers,
            data=data
        )
        return response