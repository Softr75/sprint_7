import pytest
import allure
from methods.courier_methods import CourierMethods


@allure.feature("Создание курьера")
class TestCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, cleanup_courier):
        courier_methods = CourierMethods()
        params, _, _ = courier_methods.create_courier()
        login_response, status = courier_methods.login_courier(params["login"], params["password"])
        cleanup_courier.append(login_response.get("id"))
        assert params and status == 200 and "id" in login_response, (f"Не удалось создать курьера: {params}, ответ логина: {login_response}")
        