
import pytest
import requests
from faker import Faker
from api.endpoints import Endpoints

fake = Faker()

@pytest.fixture
def registered_user():
    payload = {
        'email': fake.email(),
        'password': fake.password(),
        'name': fake.name()
    }
    
    url = Endpoints.POST_USER_REGISTER_ENDPOINT
    response = requests.post(url, data=payload)
    
    if response.status_code != 200:
        payload = {
            'email': fake.email(),
            'password': fake.password(),
            'name': fake.name()
        }
        response = requests.post(url, data=payload)
    
    assert response.status_code == 200, f"Registration failed: {response.text}"
    
    access_token = response.json().get('accessToken')
    
    yield {
        'access_token': access_token,
        'payload': payload
    }
    
    if access_token:
        headers = {'Authorization': access_token}
        requests.delete(Endpoints.DELETE_USER_DATA_ENDPOINT, headers=headers)