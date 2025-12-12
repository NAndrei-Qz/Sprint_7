import allure
import pytest
import requests
from url import Url
from data import TestData
from api_methods import ApiMethods


class TestCreateCourier:
    @allure.title('Проверка успешного создания курьера')
    @allure.description('Создаётся аккаунт курьера, данные из ответа сохраняются в переменную, аккаунт удаляется. '
                        'Затем производится проверка статус-кода ответа и сообщения об успешном создании')
    def test_create_courier_is_success(self):
        response = ApiMethods.create_account(TestData.LOGIN, TestData.PASSWORD, TestData.FIRST_NAME)
        login_courier = ApiMethods.login_courier(TestData.LOGIN, TestData.PASSWORD)
        courier_id = login_courier.json()['id']
        ApiMethods.delete_courier(courier_id)
        assert response.status_code == 201 and response.text == TestData.RESPONSE_200


    @allure.title('Негативная проверка на создание уже существующего курьера')
    @allure.description(
        'Создаётся аккаунт, после чего повторяется попытка создания курьера с теми же данными. Проверяется статус-код и сообщение'
        'и тело ответа. Аккаунт удаляется')
    def test_create_with_duplicate_data(self, create_login_delete_courier):
        response = ApiMethods.create_account(create_login_delete_courier[0], create_login_delete_courier[1],
                                             create_login_delete_courier[2])
        assert response.status_code == 409 and response.json()['message'] == TestData.RESPONSE_409


    @allure.title('Негативная проверка на заполнение не всех обязательных полей при создании курьера')
    @allure.description('Создаётся курьер без передачи логина/пароля или логина и пароля, проверяется статус-код и сообщение')
    @pytest.mark.parametrize(
        'payload',
        [
            ({"password": TestData.PASSWORD, "firstName": TestData.FIRST_NAME}),
            ({"login": TestData.LOGIN, "firstName": TestData.FIRST_NAME}),
            ({"firstName": TestData.FIRST_NAME})
        ]
    )
    def test_create_without_required_fields(self, payload):
        response = requests.post(url=Url.COURIER_API, json=payload)
        assert response.status_code == 400 and response.json()['message'] == TestData.RESPONSE_400_CREATE


    @allure.title('Негативная проверка на передачу пустого поля вместо обязательного параметра при создании курьера')
    @allure.description(
        'Создаётся аккаунт с пустым полем вместо логина или пароля, проверяется статус-код "400" и сообщение')
    @pytest.mark.parametrize(
        'data',
        [
            (['', TestData.PASSWORD, TestData.FIRST_NAME]),
            ([TestData.LOGIN, '', TestData.FIRST_NAME]),
        ]
    )
    def test_create_courier_with_empty_field(self, data):
        response = ApiMethods.create_account(data[0], data[1], data[2])
        assert response.status_code == 400 and response.json()['message'] == TestData.RESPONSE_400_CREATE


    @allure.title('Негативная проверка на создание аккаунта курьера с уже существующим логином')
    @allure.description(
        'Создаётся аккаунт, после чего повторяется попытка создания курьера с тем же логином. Проверяется статус-код и сообщение.'
        'Аккаунт удаляется')
    def test_create_with_duplicate_login(self, create_login_delete_courier):
        response = ApiMethods.create_account(create_login_delete_courier[0], TestData.PASSWORD, TestData.FIRST_NAME)
        assert response.status_code == 409 and response.json()['message'] == TestData.RESPONSE_409
