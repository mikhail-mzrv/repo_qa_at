import requests
import time
from data.users import USERS


class GetToken:
    BASE_URL = 'https://at-stg.sergey-dev.online/api'

    @staticmethod
    def get_token(user_index=0):
        user = USERS[user_index]

        time.sleep(5)

        response = requests.post(
            f'{GetToken.BASE_URL}/v2/account/login-by-password',
            json={
                'login': user['login'],
                'password': user['password']
            }
        )

        data = response.json()

        if data.get('status') != 'Success':
            raise RuntimeError(f'LOGIN FAILED: {data}')

        return data['data']['token']
