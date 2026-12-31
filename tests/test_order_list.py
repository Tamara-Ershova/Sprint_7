import pytest
import requests
from data import BASE_URL

class TestOrderList:

    def test_get_order_list(self, create_order):
        response = requests.get(f"{BASE_URL}/api/v1/orders")

        assert response.status_code == 200
        assert isinstance(response.json()["orders"], list)
        assert len(response.json()["orders"]) > 0