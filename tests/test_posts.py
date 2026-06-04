import pytest
from data.test_data import OK_DATA, BAD_DATA, UPDATED_DATA


@pytest.mark.parametrize('data', BAD_DATA)
def test_create_post_negative(user_token, create_post_endpoint, data):
    token = user_token(0)
    response = create_post_endpoint.create_post(token, data)

    if isinstance(data['title'], int) or isinstance(data['text'], int):
        assert response.status_code == 200
    else:
        assert response.status_code in (400, 422)


def test_get_posts(user_token, user_posts_endpoint):
    token = user_token(0)
    response = user_posts_endpoint.get_posts(token)
    assert response.status_code == 200


def test_create_post(user_token, create_post_endpoint):
    token = user_token(0)

    response = create_post_endpoint.create_post(token, OK_DATA)

    assert response.status_code == 200


def test_update_post(user_token, create_post_endpoint, update_post_endpoint):
    token = user_token(0)

    post_id = create_post_endpoint.create_post(token, OK_DATA).json()['data']

    response = update_post_endpoint.update_post(
        token,
        post_id,
        UPDATED_DATA
    )

    assert response.status_code == 200


def test_delete_post(user_token, create_post_endpoint, delete_post_endpoint):
    token = user_token(0)

    post_id = create_post_endpoint.create_post(token, OK_DATA).json()['data']

    response = delete_post_endpoint.delete_post(
        token,
        post_id
    )

    assert response.status_code == 200
