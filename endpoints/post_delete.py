import requests
from data.test_data import BASE_URL


class PostDelete:

    def delete_post(self, token, post_id):
        self.response = requests.post(
            f'{BASE_URL}/v2/post/{post_id}/delete',
            headers={
                'Authorization': f'Bearer {token}'
            }
        )

        return self.response

    def check_response_status_code(self):
        assert self.response.status_code == 200
