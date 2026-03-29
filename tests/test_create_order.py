import pytest
import allure
from utils.data import ORDER_DATA_1, ORDER_DATA_2
from methods.orders_methods import OrderMethods


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Успешное создание заказа")
    @pytest.mark.parametrize("order_data", [ORDER_DATA_1, ORDER_DATA_2])
    def test_create_order(self, courier, order_data):
        _, _ = courier
        order_methods = OrderMethods()
        status_code, response = order_methods.post_order(order_data)
        
        assert status_code == 201 and response, (
            f'Status: {status_code}, Response: {response}')