import allure
from methods.orders_methods import OrderMethods


@allure.feature("Получение списка заказов")
class TestGetOrders:

    @allure.title("Успешное получение спискаgi")
    def test_get_orders_success(self):
        order_methods = OrderMethods()
        status_code, response = order_methods.get_orders()
        assert status_code == 200 and response
        