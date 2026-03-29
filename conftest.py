import pytest
from methods.courier_methods import CourierMethods

@pytest.fixture()
def courier():
    courier_methods = CourierMethods()
    _, token, courier_id = courier_methods.create_courier()
    yield token, courier_id
    if courier_id:
        CourierMethods().delete_courier(courier_id)

@pytest.fixture()
def cleanup_courier():
    ids = []
    yield ids
    courier_methods = CourierMethods()
    for courier_id in ids:
        courier_methods.delete_courier(courier_id)