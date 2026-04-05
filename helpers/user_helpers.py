import requests
import allure
from faker import Faker
from api.endpoints import Endpoints

class UserRegistration:

    @staticmethod
    @allure.step('Генерация данных пользователя')
    def generate_user_data(test_type=None):
        
        fake = Faker()
    
        if test_type is None or test_type == 'valid':
            return {
                'email': fake.email(),
                'password': fake.password(),
                'name': fake.name()
            }
       
        if test_type == 'no_email':
            return {
                'email': '',
                'password': fake.password(),
                'name': fake.name()
            }
        
        if test_type == 'no_password':
            return {
                'email': fake.email(),
                'password': '',
                'name': fake.name()
            }
        
        if test_type == 'no_name':
            return {
                'email': fake.email(),
                'password': fake.password(),
                'name': ''
            }
         
        return {
            'email': fake.email(),
            'password': fake.password(),
            'name': fake.name()
        }

    @staticmethod
    @allure.step('Регистрация нового пользователя')
    def register_new_user(test_type='valid'):
        payload = UserRegistration.generate_user_data(test_type)
        response = requests.post(Endpoints.POST_USER_REGISTER_ENDPOINT, data=payload)

        if test_type != 'valid':
            return {
                'access_token': None,
                'payload': payload,
                'response': response
            }

        assert response.status_code == 200, f"Ожидался статус код 200, но получили {response.status_code}"
        assert response.json()['success'] == True, "Регистрация пользователя не удалась"
        
        access_token = response.json().get('accessToken')
        return {
            'access_token': access_token,
            'payload': payload
        }

    @staticmethod
    @allure.step('Удаление пользователя')
    def delete_user(access_token):
        if not access_token:
            return None
            
        url = Endpoints.DELETE_USER_DATA_ENDPOINT
        headers = {'Authorization': access_token}
        response = requests.delete(url, headers=headers)
        return response