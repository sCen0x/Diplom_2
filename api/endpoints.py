class Endpoints:

    MAIN_URL = 'https://stellarburgers.education-services.ru'

    POST_USER_REGISTER_ENDPOINT = f'{MAIN_URL}/api/auth/register'
    POST_USER_AUTHORIZATION_ENDPOINT = f'{MAIN_URL}/api/auth/login'
    DELETE_USER_DATA_ENDPOINT = f'{MAIN_URL}/api/auth/user'
    GET_INGREDIENTS_LIST_ENDPOINT = f'{MAIN_URL}/api/ingredients'
    POST_CREATE_ORDER_ENDPOINT = f'{MAIN_URL}/api/orders'
    
    