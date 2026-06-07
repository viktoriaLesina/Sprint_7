import allure
import requests
from urls import CREATE_ORDER_URL, ORDER_LIST_URL


class OrderApi:

    @staticmethod
    @allure.step('Create order')
    def create_order(payload):
        return requests.post(CREATE_ORDER_URL, json=payload)

    @staticmethod
    @allure.step('Get orders list')
    def get_order_list():
        return requests.get(ORDER_LIST_URL)