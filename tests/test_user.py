import requests
import allure
from api.endpoints import Endpoints
from helpers.user_helpers import UserRegistration

class TestCreateUser:

    @allure.title('Успешное создание учетной записи пользователя с корректными данными')
    def test_valid_user_registration(self, registered_user):
        access_token = registered_user['access_token']
        payload = registered_user['payload']
        assert access_token is not None
        assert payload is not None

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_invalid_user_registration_already_exists(self, registered_user):
        payload = registered_user['payload']
        url = Endpoints.POST_USER_REGISTER_ENDPOINT
        response_repeat = requests.post(url, data=payload)
        assert response_repeat.status_code == 403
        assert response_repeat.json()['success'] == False
        assert response_repeat.json()['message'] == 'User already exists'

    @allure.title('Нельзя создать пользователя с незаполненным полем email')
    def test_invalid_user_registration_empty_email(self):
        url = Endpoints.POST_USER_REGISTER_ENDPOINT
        payload = UserRegistration.generate_user_data('no_email')
        response = requests.post(url, data=payload)
        assert (response.status_code == 403 and response.json()['success'] == False)


    @allure.title('Нельзя создать пользователя с незаполненным полем password')
    def test_invalid_user_registration_empty_password(self):
        url = Endpoints.POST_USER_REGISTER_ENDPOINT
        payload = UserRegistration.generate_user_data('no_password')
        response = requests.post(url, data=payload)
        assert (response.status_code == 403 and response.json()['success'] == False)

    @allure.title('Нельзя создать пользователя с незаполненным полем name')
    def test_invalid_user_registration_empty_name(self):
        url = Endpoints.POST_USER_REGISTER_ENDPOINT
        payload = UserRegistration.generate_user_data('no_name')
        response = requests.post(url, data=payload)
        assert (response.status_code == 403 and response.json()['success'] == False)


class TestLoginUser:

    @allure.title('Успешная авторизация пользователя с корректными данными')
    def test_valid_user_authorization(self, registered_user):
        payload = registered_user['payload']
        url_authorize = Endpoints.POST_USER_AUTHORIZATION_ENDPOINT
        response_authorize = requests.post(url_authorize, data=payload)
        assert response_authorize.status_code == 200 and response_authorize.json()['success'] == True

    @allure.title('Система не позволяет авторизоваться с неправильным паролем')
    def test_invalid_user_authorization_wrong_password(self, registered_user):
        payload_authorize = {
            'email': registered_user['payload']['email'],
            'password': 'wrong_password_123'
        }
        url_authorize = Endpoints.POST_USER_AUTHORIZATION_ENDPOINT
        response_authorize = requests.post(url_authorize, data=payload_authorize)
        assert response_authorize.status_code == 401 and response_authorize.json()['success'] == False

    @allure.title('Система не позволяет авторизоваться с неправильным логином')
    def test_invalid_user_authorization_wrong_email(self, registered_user):
        payload_authorize = {
            'email': 'wrong_email@gmail.com',
            'password': registered_user['payload']['password']
        }
        url_authorize = Endpoints.POST_USER_AUTHORIZATION_ENDPOINT
        response_authorize = requests.post(url_authorize, data=payload_authorize)
        assert response_authorize.status_code == 401 and response_authorize.json()['success'] == False