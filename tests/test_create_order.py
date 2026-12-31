import pytest
import requests
from data import BASE_URL, ORDER_DATA

class TestOrderCreate:

    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ])
    
    def test_create_order_success(self,color):
        payload = ORDER_DATA.copy()
        if color is not None:
            payload["color"] = color
        

        response = requests.post(f"{BASE_URL}/api/v1/orders", json=payload)

        assert response.status_code == 201
        assert "track" in response.json()

    
