import allure
from api_methods import ApiMethods

class TestListOfOrders:
    @allure.title('Проверка ответа на запрос списка заказов на наличие списка')
    @allure.description('Отправляется запрос на получение списка заказов, проверяется статус-код и сообщение.'
                        'Проверяется наличие списка "orders" в ответе')
    def test_get_list_of_orders(self):
        response = ApiMethods.get_list_of_orders()
        assert response.status_code == 200 and "orders" in response.text

