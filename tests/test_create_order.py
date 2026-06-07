import allure
import pytest
from api.order_api import OrderApi
from data import OrderData


@allure.feature('Orders')
class TestCreateOrder:

    @allure.title('Order can be created with different color options')
    @pytest.mark.parametrize('color', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        []
    ])
    def test_create_order_with_different_colors_success(self, color):
        payload = OrderData.ORDER_BODY.copy()
        payload['color'] = color

        response = OrderApi.create_order(payload)

        assert response.status_code == 201
        assert 'track' in response.json()