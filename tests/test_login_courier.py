import allure
import requests
from url import Url
from data import TestData
from api_methods import ApiMethods


class TestLoginCourier:
    login_courier = None
    password_courier = None

    @classmethod
    def setup_class(cls):
        registration_data = ApiMethods.register_new_courier_and_return_login_password()
        ApiMethods.create_account(registration_data[0], registration_data[1], registration_data[2])
        cls.login_courier = registration_data[0]
        cls.password_courier = registration_data[1]

    @allure.title('Проверка успешной авторизации курьера')
    @allure.description('Осуществляется вход в аккаунт, проверяется статус-код и сообщение')
    def test_login_courier(self):
        response = ApiMethods.login_courier(self.login_courier, self.password_courier)
        assert response.status_code == 200 and 'id' in response.text


    @allure.title('Негативная проверка на вход без заполнения обязательного поля')
    @allure.description("Осуществялется попытка входа в аккаунт без заполнения поля 'логин'")
    def test_auth_without_login(self):
        response = requests.post(url=Url.LOGIN_API, json={"password": self.password_courier})
        assert response.status_code == 400 and response.json()['message'] == TestData.RESPONSE_400_LOGIN

    @allure.title('Негативная проверка на вход без заполнения обязательного поля')
    @allure.description("Осуществялется попытка входа в аккаунт без заполнения поля 'пароль'")
    def test_auth_without_password(self):
        response = requests.post(url=Url.LOGIN_API, json={"login": self.login_courier, "password": ''})
        assert response.status_code == 400 and response.json()['message'] == TestData.RESPONSE_400_LOGIN


    @allure.title('Негативная проверка на ввод данных с неверным логином')
    @allure.description('Осуществялется попытка входа с ошибкой в логине, проверяется статус-код и сообщение')
    def test_auth_with_wrong_login(self):
        response = ApiMethods.login_courier(f"{self.login_courier}0", self.password_courier)
        assert response.status_code == 404 and response.json()['message'] == TestData.RESPONSE_404

    @allure.title('Негативная проверка на ввод данных с неверным паролем')
    @allure.description('Осуществялется попытка входа с ошибкой в пароле, проверяется статус-код и сообщение')
    def test_auth_with_wrong_password(self):
        response = ApiMethods.login_courier(self.login_courier, f"{self.password_courier}3")
        assert response.status_code == 404 and response.json()['message'] == TestData.RESPONSE_404

    @allure.title('Проверка невозможности авторизоваться под несуществующим пользователем')
    @allure.description('Осуществляется вход по несуществующим логину и паролю')
    def test_auth_not_registered_courier(self):
        response = ApiMethods.login_courier(f"{self.login_courier}noreg", f"{self.password_courier}noreg")
        assert response.status_code == 404 and response.json()['message'] == TestData.RESPONSE_404

    @allure.title('Проверка возврата id при успешном входе')
    @allure.description('Осуществляется вход с существующими логином и паролем, проверяетСЯ статус-код'
                        'и наличие id в тексте ответа')
    def test_return_id_after_auth(self):
        response = ApiMethods.login_courier(self.login_courier, self.password_courier)
        assert response.status_code == 200 and 'id' in response.text

    @classmethod
    def teardown_class(cls):
        id_courier = ApiMethods.login_courier(cls.login_courier, cls.password_courier).json()['id']
        ApiMethods.delete_courier(id_courier)
