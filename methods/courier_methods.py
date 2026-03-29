import json
import allure
import requests
from utils.data import BASE_URL, COURIERS_URL
from utils.helpers import register_new_courier_and_return_login_password


class CourierMethods:
    def __init__(self):
        self.url = f"{BASE_URL}{COURIERS_URL}"
        self.headers = {"Content-Type": "application/json"}

    @allure.step("Создаем курьера")
    def create_courier(self):
            login, password, first_name = register_new_courier_and_return_login_password()
            params = {
                "login": login,
                "password": password,
                "firstName": first_name
            }
            response = requests.post(self.url, json=params, headers=self.headers)
            try:
                response_json = response.json()
                courier_id = response_json.get("id")
                token = response_json.get("token")
                return params, token, courier_id
            except Exception:
                return params, None, None
        
    @allure.step("Курьер логинится")
    def login_courier(self, login, password):
        payload = {"login": login, "password": password}
        response = requests.post(f"{BASE_URL}courier/login", json=payload, headers=self.headers)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return None, response.status_code

    @allure.step("Удаляем курьера")
    def delete_courier(self, courier_id):
        response = requests.delete(f"{self.url}/{courier_id}", headers=self.headers)
        return response.status_code, response.text