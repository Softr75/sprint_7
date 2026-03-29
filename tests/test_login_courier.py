import pytest
import allure
from methods.courier_methods import CourierMethods


@allure.feature("Логин курьера")
class TestLogin:

    @allure.title("Успешный логин курьера")
    def test_login_courier_success(self):
        courier_methods = CourierMethods()
        courier_data, _, _ = courier_methods.create_courier()
        login_response, login_status = courier_methods.login_courier(
            courier_data["login"], courier_data["password"])
        assert login_status == 200 and "id" in login_response