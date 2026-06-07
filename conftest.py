import pytest
from api.courier_api import CourierApi
from helpers import generate_courier_data


@pytest.fixture
def courier_data():
    return generate_courier_data()


@pytest.fixture
def created_courier():
    payload = generate_courier_data()
    CourierApi.create_courier(payload)

    yield payload

    login_response = CourierApi.login_courier({
        'login': payload['login'],
        'password': payload['password']
    })

    if login_response.status_code == 200:
        courier_id = login_response.json()['id']
        CourierApi.delete_courier(courier_id)