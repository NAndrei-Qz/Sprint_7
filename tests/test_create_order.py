import allure
import pytest
from data import TestData
from api_methods import ApiMethods

class TestOrder:
    @allure.title('Проверка создания заказа с выбором цвета: BLACK, GREY, оба цвета, без указания цвета')
    @allure.description('Создаётся заказ, в результате проверяется статус-код успешного заказа и сообщение')
    @pytest.mark.parametrize(
        'color',
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            []
        ]
    )
    def test_create_order_with_different_color(self, color):
        TestData.ORDER_DATA["color"] = color
        response = ApiMethods.create_order(TestData.ORDER_DATA)
        assert response.status_code == 201 and 'track' in response.text

