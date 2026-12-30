import pytest
from helpers import create_courier, generate_random_string

class TestCreateCourier:
    def test_create_courier(self, courier_data):
        response = create_courier(courier_data)
        assert response.status_code == 201
        assert response.json() == {'ok': True}

    def test_create_duplicate_courier(self,courier):
        response = create_courier(courier)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."   

    @pytest.mark.parametrize("payload", [
    {"password": generate_random_string(10), "firstName": generate_random_string(10)}, # без логина
    {"login": generate_random_string(10), "firstName": generate_random_string(10)}, # без пароля
    {"login": "", "password": generate_random_string(10)}, # пустой логин
    {"login": generate_random_string(10), "password": ""} # пустой пароль
    ])

    def test_create_courier_without_required_fields(self, payload):
        response = create_courier(payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

        

    