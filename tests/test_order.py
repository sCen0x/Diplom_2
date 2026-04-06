import requests
import allure
from api.endpoints import Endpoints
from helpers.order_helpers import OrderHelpers


class TestCreateOrder:

    @allure.title('Успешное создание заказа с авторизацией и ингредиентами')
    def test_valid_order_created(self, registered_user):
        url = Endpoints.POST_CREATE_ORDER_ENDPOINT
        headers = {'Authorization': registered_user['access_token']}
        payload = {'ingredients': OrderHelpers.generate_ingredient_list()}

        with allure.step('Отправить POST запрос на создание заказа'):
            response = requests.post(url, headers=headers, json=payload)
        with allure.step('Проверить ответ сервера'):
            response_data = response.json()
            assert response.status_code == 200 and response_data['success'] is True

    @allure.title('Успешное создание заказа без авторизации и с ингредиентами')
    def test_valid_order_created_not_authorized(self):
        url = Endpoints.POST_CREATE_ORDER_ENDPOINT
        headers = {'Authorization': None}
        payload = {'ingredients': OrderHelpers.generate_ingredient_list()}

        with allure.step('Отправить POST запрос на создание заказа без авторизации'):
            response = requests.post(url, headers=headers, json=payload)
        with allure.step('Проверить ответ сервера'):
            response_data = response.json()
            assert response.status_code == 200 and response_data['success'] is True

    @allure.title('Неуспешное создание заказа без ингредиентов')
    def test_invalid_create_order_without_ingredients_(self, registered_user):
        url = Endpoints.POST_CREATE_ORDER_ENDPOINT
        headers = {'Authorization': registered_user['access_token']}
        payload = {'ingredients': None}

        with allure.step('Отправить POST запрос на создание заказа без ингредиентов'):
            response = requests.post(url, headers=headers, json=payload)
        with allure.step('Проверить ответ сервера'):
            response_data = response.json()
            assert response.status_code == 400 and response_data['message'] == 'Ingredient ids must be provided'

    @allure.title('Неуспешное создание заказа с неверным хешем ингредиентов')
    def test_invalid_create_order_wrong_ingredient_hash(self, registered_user):
        url = Endpoints.POST_CREATE_ORDER_ENDPOINT
        headers = {'Authorization': registered_user['access_token']}
        payload = {'ingredients': OrderHelpers.generate_random_string()}

        with allure.step('Отправить POST запрос на создание заказа с неверным хешем'):
            response = requests.post(url, headers=headers, json=payload)
        with allure.step('Проверить ответ сервера'):
            assert response.status_code == 500