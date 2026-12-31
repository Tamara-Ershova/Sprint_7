import pytest
from helpers import login_courier, generate_courier_payload
from data import ERROR_NOT_ENOUGH_DATA_LOGIN, ERROR_ACCOUNT_NOT_FOUND

class TestLoginCourier:
    def test_login_courier_successful(self,courier: dict[str, str]):
        response = login_courier(courier["login"], courier["password"])
        assert response.status_code == 200
        assert "id" in response.json()     

    @pytest.mark.parametrize("login, password", [
    ("", "password"), 
    ("login", None), 
    (None, "password"), 
    ("login", "")
    ])

    def test_login_courier_without_required_fields(self, login, password):
        response = login_courier(login, password)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_NOT_ENOUGH_DATA_LOGIN       

    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_login_with_wrong_credentials(self, courier, wrong_field):
        login = courier["login"]
        password = courier["password"]

        if wrong_field == "login":
            login = login + "wrong"
        else:
            password = password + "wrong"

        response = login_courier(login, password)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_ACCOUNT_NOT_FOUND

    def test_login_non_existent_courier(self):
        fake_data = generate_courier_payload()

        response = login_courier(fake_data["login"], fake_data["password"])
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_ACCOUNT_NOT_FOUND