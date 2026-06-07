import allure
import requests
from urls import CREATE_COURIER_URL, LOGIN_COURIER_URL, DELETE_COURIER_URL


class CourierApi:

    @staticmethod
    @allure.step('Create courier')
    def create_courier(payload):
        return requests.post(CREATE_COURIER_URL, json=payload)

    @staticmethod
    @allure.step('Login courier')
    def login_courier(payload):
        return requests.post(LOGIN_COURIER_URL, json=payload)

    @staticmethod
    @allure.step('Delete courier with id: {courier_id}')
    def delete_courier(courier_id):
        return requests.delete(f'{DELETE_COURIER_URL}/{courier_id}')