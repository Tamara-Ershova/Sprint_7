import pytest
import requests
from helpers import generate_courier_payload, create_courier, login_courier,delete_courier
from data import ORDER_DATA, BASE_URL

@pytest.fixture
def courier():
    payload = generate_courier_payload()
    create_courier(payload)
    yield payload

    login_response = login_courier(payload["login"], payload["password"])
    if login_response.status_code ==200:
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)
        
@pytest.fixture
def courier_data():
    payload = generate_courier_payload()
    yield payload

    login_response = login_courier(payload["login"], payload["password"])
    if login_response.status_code ==200:
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)

@pytest.fixture
def create_order():
    response = requests.post(f"{BASE_URL}/api/v1/orders", json=ORDER_DATA.copy())
    track = response.json()["track"]

    yield track # <-- здесь запускается и полностью проходит твой тест

 
    requests.put(f"{BASE_URL}/api/v1/orders/cancel", params={"track": track})

