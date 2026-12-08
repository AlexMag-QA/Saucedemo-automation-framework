import pytest

from config.api_settings import (
    JSONPLACEHOLDER_BASE_URL,
    PLAYWRIGHT_API_TIMEOUT,
)


@pytest.mark.regression
def test_get_post(playwright):
    api_context = playwright.request.new_context(
        timeout=PLAYWRIGHT_API_TIMEOUT
    )

    try:
        response = api_context.get(
            f"{JSONPLACEHOLDER_BASE_URL}/posts/1"
        )

        assert response.status == 200

        data = response.json()

        assert data["id"] == 1
        assert data["userId"] == 1

    finally:
        api_context.dispose()