import requests

from config.api_settings import (
    JSONPLACEHOLDER_BASE_URL,
    REQUEST_TIMEOUT,
)


def test_get_posts_by_user():
    params = {
        "userId": 1
    }

    response = requests.get(
        f"{JSONPLACEHOLDER_BASE_URL}/posts",
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    for post in data:
        assert post["userId"] == params["userId"]


def test_get_post_by_user_and_id():
    params = {
        "userId": 1,
        "id": 5
    }

    response = requests.get(
        f"{JSONPLACEHOLDER_BASE_URL}/posts",
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["userId"] == params["userId"]
    assert data[0]["id"] == params["id"]


def test_get_posts_with_headers_and_params():
    headers = {
        "Accept": "application/json",
    }

    params = {
        "userId": 1,
    }

    response = requests.get(
        f"{JSONPLACEHOLDER_BASE_URL}/posts",
        headers=headers,
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    assert response.request.headers["Accept"] == headers["Accept"]

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    for post in data:
        assert post["userId"] == params["userId"]
