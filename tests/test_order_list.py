import allure
from api.order_api import OrderApi


@allure.feature('Orders')
class TestOrderList:

    @allure.title('Order list returns orders')
    def test_get_order_list_success(self):
        response = OrderApi.get_order_list()

        assert response.status_code == 200
        assert 'orders' in response.json()
        assert isinstance(response.json()['orders'], list)