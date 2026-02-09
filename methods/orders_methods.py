import json
import allure
import requests
from utils.data import BASE_URL, ORDERS_URL


class OrderMethods:

    def __init__(self):
        self.url = f'{BASE_URL}{ORDERS_URL}'

    @allure.step("Создание заказа")
    def post_order(self, params):
        response = requests.post(
            f'{self.url}', json=params)
        try:
            return response.status_code, response.json()
        except json.JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Получение списка заказов")
    def get_orders(self):
        response = requests.get(self.url)
        return response.status_code, response.json()