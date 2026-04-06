import requests
import allure
from api.endpoints import Endpoints
from helpers.user_helpers import UserRegistration

class TestCreateUser:

    @allure.title('Успешное создание учетной записи пользователя с корректными данными')
    def test_valid_user_registration(self):
        with allure.step('Зарегистрировать нового пользователя с корректными данными'):
            user_data = UserRegistration.register_new_user('valid')
            access_token = user_data['access_token']
            payload = user_data['payload']

        with allure.step('Проверить, что access_token и payload не пустые'):
            assert access_token is not None
            assert payload is not None

        with allure.step('Удалить созданного пользователя'):
            UserRegistration.delete_user(access_token)

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_invalid_user_registration_already_exists(self, registered_user):
        payload = registered_user['payload']
        url = Endpoints.POST_USER_REGISTER_ENDPOINT

        with allure.step('Отправить POST запрос на регистрацию существующего пользователя'):
            response_repeat = requests.post(url, data=payload)

        with allure.step('Проверить ответ сервера'):
            assert response_repeat.status_code == 403
            assert response_repeat.json()['success'] == False
            assert response_repeat.json()['message'] == 'User already exists'

    @allure.title('Нельзя создать пользователя с незаполненным полем email')
    def test_invalid_user_registration_empty_email(self):
        url = Endpoints.POST_USER_REGISTER_ENDPOINT

        with allure.step('Сгенерировать данные пользователя без email'):
            payload = UserRegistration.generate_user_data('no_email')

        with allure.step('Отправить POST запрос на регистрацию без email'):
            response = requests.post(url, data=payload)

        with allure.step('Проверить ответ сервера'):
               
            assert response.status_code == 403
            assert response.json()['success'] == False
            assert response.json()['message'] == 'Email, password and name are required fields'


    @allure.title('Нельзя создать пользователя с незаполненным полем password')
    def test_invalid_user_registration_empty_password(self):
        url = Endpoints.POST_USER_REGISTER_ENDPOINT

        with allure.step('Сгенерировать данные пользователя без password'):
            payload = UserRegistration.generate_user_data('no_password')

        with allure.step('Отправить POST запрос на регистрацию без password'):   
            response = requests.post(url, data=payload)

        with allure.step('Проверить ответ сервера'):
              
            assert response.status_code == 403
            assert response.json()['success'] == False
            assert response.json()['message'] == 'Email, password and name are required fields'

    @allure.title('Нельзя создать пользователя с незаполненным полем name')
    def test_invalid_user_registration_empty_name(self):
        url = Endpoints.POST_USER_REGISTER_ENDPOINT

        with allure.step('Сгенерировать данные пользователя без name'):
            payload = UserRegistration.generate_user_data('no_name')

        with allure.step('Отправить POST запрос на регистрацию без name'):
            response = requests.post(url, data=payload)

        with allure.step('Проверить ответ сервера'):
            assert response.status_code == 403
            assert response.json()['success'] == False
            assert response.json()['message'] == 'Email, password and name are required fields'


class TestLoginUser:

    @allure.title('Успешная авторизация пользователя с корректными данными')
    def test_valid_user_authorization(self, registered_user):
        payload = registered_user['payload']
        url_authorize = Endpoints.POST_USER_AUTHORIZATION_ENDPOINT

        with allure.step('Отправить POST запрос на авторизацию с корректными данными'):
            response_authorize = requests.post(url_authorize, data=payload)

        with allure.step('Проверить ответ сервера'):
            assert response_authorize.status_code == 200 and response_authorize.json()['success'] == True

    @allure.title('Система не позволяет авторизоваться с неправильным паролем')
    def test_invalid_user_authorization_wrong_password(self, registered_user):

        with allure.step('Сформировать payload с неправильным паролем'):
            payload_authorize = {
            'email': registered_user['payload']['email'],
            'password': 'wrong_password_123'
            }
        url_authorize = Endpoints.POST_USER_AUTHORIZATION_ENDPOINT

        with allure.step('Отправить POST запрос на авторизацию с неправильным паролем'):
            response_authorize = requests.post(url_authorize, data=payload_authorize)

        with allure.step('Проверить ответ сервера'):
            assert response_authorize.status_code == 401
            assert response_authorize.json()['success'] == False
            assert response_authorize.json()['message'] == 'email or password are incorrect'

    @allure.title('Система не позволяет авторизоваться с неправильным логином')
    def test_invalid_user_authorization_wrong_email(self, registered_user):

        with allure.step('Сформировать payload с неправильным email'):
            payload_authorize = {
            'email': 'wrong_email@gmail.com',
            'password': registered_user['payload']['password']
            }
        url_authorize = Endpoints.POST_USER_AUTHORIZATION_ENDPOINT

        with allure.step('Отправить POST запрос на авторизацию с неправильным email'):
            response_authorize = requests.post(url_authorize, data=payload_authorize)

        with allure.step('Проверить ответ сервера'):
            assert response_authorize.status_code == 401
            assert response_authorize.json()['success'] == False
            assert response_authorize.json()['message'] == 'email or password are incorrect'