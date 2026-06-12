import requests
from data.test_data import BASE_URL


class UserPosts:

    def get_posts(self, token):
        self.response = requests.get(
            f'{BASE_URL}/v2/account/posts',
            headers={
                'Authorization': f'Bearer {token}'
            }
        )

        return self.response

    def check_response_status_code(self):
        assert self.response.status_code == 200
