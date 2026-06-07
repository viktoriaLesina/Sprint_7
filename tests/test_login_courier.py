import allure
from api.courier_api import CourierApi
from helpers import generate_random_string


@allure.feature('Courier login')
class TestLoginCourier:

    @allure.title('Courier can log in')
    def test_login_courier_success(self, created_courier):
        response = CourierApi.login_courier({
            'login': created_courier['login'],
            'password': created_courier['password']
        })

        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title('Cannot log in without login')
    def test_login_courier_without_login_error(self, created_courier):
        response = CourierApi.login_courier({
            'password': created_courier['password']
        })

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для входа'

    @allure.title('Cannot log in with wrong password')
    def test_login_courier_with_wrong_password_error(self, created_courier):
        response = CourierApi.login_courier({
            'login': created_courier['login'],
            'password': generate_random_string()
        })

        assert response.status_code in [400, 404]
        assert response.json()['message'] in [
            'Недостаточно данных для входа',
            'Учетная запись не найдена'
        ]

    @allure.title('Cannot log in as nonexistent courier')
    def test_login_nonexistent_courier_error(self):
        response = CourierApi.login_courier({
            'login': generate_random_string(),
            'password': generate_random_string()
        })

        assert response.status_code in [400, 404]
        assert response.json()['message'] in [
            'Недостаточно данных для входа',
            'Учетная запись не найдена'
        ]