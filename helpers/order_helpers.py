import allure
import random
import string
from api.endpoints import Endpoints
import requests

class OrderHelpers:
    @allure.step('Создание списка ингредиентов')
    def generate_ingredient_list():
        url = Endpoints.GET_INGREDIENTS_LIST_ENDPOINT
        response = requests.get(url)
        if response.status_code != 200:
            raise Exception(f'Ошибка при получении ингредиентов: {response.status_code}')
        data = response.json().get('data', [])

        if len(data) < 1:
            raise Exception('Недостаточно ингредиентов для создания заказа')
        num_ingredients = random.randint(1, min(5, len(data)))
        ingredient_list = random.sample([ingredient['_id'] for ingredient in data], num_ingredients)

        return ingredient_list

    @allure.step('Генерируем рандомный неправильный хеш')
    def generate_random_string(length=24): 
        characters = string.ascii_letters + string.digits

        return ''.join(random.choice(characters) for _ in range(length))