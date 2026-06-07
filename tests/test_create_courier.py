import allure
import pytest
from api.courier_api import CourierApi


@allure.feature('Courier')
class TestCreateCourier:

    @allure.title('Courier can be created')
    def test_create_courier_success(self, courier_data):
        response = CourierApi.create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

        login_response = CourierApi.login_courier({
            'login': courier_data['login'],
            'password': courier_data['password']
        })
        courier_id = login_response.json()['id']
        CourierApi.delete_courier(courier_id)

    @allure.title('Cannot create two identical couriers')
    def test_create_two_identical_couriers_error(self, created_courier):
        response = CourierApi.create_courier(created_courier)

        assert response.status_code in [400, 409]
        assert response.json()['message'] in [
            'Этот логин уже используется. Попробуйте другой.',
            'Этот логин уже используется'
        ]

    @allure.title('Cannot create courier without required field')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_create_courier_without_required_field_error(self, courier_data, field):
        courier_data.pop(field)

        response = CourierApi.create_courier(courier_data)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для создания учетной записи'