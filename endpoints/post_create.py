import time
import requests
from data.test_data import BASE_URL


class PostCreate:
    def create_post(self, token, post_data):
        self.response = requests.post(
            f'{BASE_URL}/v2/post/create',
            headers={'Authorization': f'Bearer {token}'},
            json={
                'title': post_data['title'],
                'text': post_data['text'],
                'categoryCode': post_data['categoryCode']
            }
        )
        return self.response
