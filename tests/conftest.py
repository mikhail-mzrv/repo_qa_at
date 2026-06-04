import time
import pytest

from data.test_data import OK_DATA
from utils.get_token import GetToken

from endpoints.post_create import PostCreate
from endpoints.post_update import PostUpdate
from endpoints.post_delete import PostDelete
from endpoints.user_posts import UserPosts


@pytest.fixture
def user_token():
    cache = {}

    def _get(index=0):
        if index not in cache:
            cache[index] = GetToken.get_token(index)
            time.sleep(0.8)
        return cache[index]

    return _get


@pytest.fixture
def create_post(user_token):
    time.sleep(0.8)

    create_ep = PostCreate()

    token = user_token(0)

    response = create_ep.create_post(token, OK_DATA)

    data = response.json()

    if data.get('status') != 'Success':
        raise RuntimeError(f'CREATE POST FAILED: {data}')

    return data['data']


@pytest.fixture
def create_post_endpoint():
    return PostCreate()


@pytest.fixture
def update_post_endpoint():
    return PostUpdate()


@pytest.fixture
def delete_post_endpoint():
    return PostDelete()


@pytest.fixture
def user_posts_endpoint():
    return UserPosts()