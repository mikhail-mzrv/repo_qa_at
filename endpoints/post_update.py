import requests
from data.test_data import BASE_URL


class PostUpdate:

    def update_post(self, token, post_id, payload):
        self.response = requests.post(
            f'{BASE_URL}/v2/post/{post_id}/update',
            headers={
                'Authorization': f'Bearer {token}'
            },
            json={
                'title': payload['title'],
                'text': payload['text'],
                'categoryCode': payload['categoryCode'],
                'privacyDisplay': payload['privacyDisplay'],
            }
        )

        return self.response
