import requests
import random
import string
from data import BASE_URL
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

    # генерируем логин, пароль и имя курьера
def generate_courier_payload():
    payload = {
        "login":generate_random_string(10),
        "password":generate_random_string(10),
        "firstName":generate_random_string(10)
            }
    return payload

def create_courier(payload):
    response = requests.post(f"{BASE_URL}/api/v1/courier", json=payload)
    return response



def login_courier(login, password):

    payload = {
        "login": login,
        "password": password
    }

    response_login= requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload)
    return response_login

def delete_courier(courier_id):
    response_delete = requests.delete(f"{BASE_URL}/api/v1/courier/{courier_id}")
    return response_delete