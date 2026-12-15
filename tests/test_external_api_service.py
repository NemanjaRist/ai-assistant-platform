import httpx
import pytest

from app.services.external_api_service import ExternalApiService


@pytest.mark.asyncio
async def test_get_post_success():

    def handler(request: httpx.Request) -> httpx.Response:

        assert request.method == "GET"
        assert request.url.path == "/posts/1"

        return httpx.Response(
            status_code=200,
            json={
                "userId": 1,
                "id": 1,
                "title": "Test title",
                "body": "Test body"
            }
        )

    transport = httpx.MockTransport(handler)

    service = ExternalApiService(transport=transport)

    result = await service.get_post(1)

    assert result["id"] == 1
    assert result["title"] == "Test title"


@pytest.mark.asyncio
async def test_get_post_not_found():

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status_code=404)

    transport = httpx.MockTransport(handler)

    service = ExternalApiService(transport=transport)

    with pytest.raises(httpx.HTTPStatusError) as exception:

        await service.get_post(99999)

    assert exception.value.response.status_code == 404


@pytest.mark.asyncio
async def test_get_post_timeout():

    def handler(request: httpx.Request) -> httpx.Response:

        raise httpx.ReadTimeout(
            "Simulated timeout",
            request=request
        )

    transport = httpx.MockTransport(handler)

    service = ExternalApiService(transport=transport)

    with pytest.raises(httpx.TimeoutException):

        await service.get_post(1)