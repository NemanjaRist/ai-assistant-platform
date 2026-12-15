import httpx


class ExternalApiService:

    def __init__(
        self,
        timeout: float = 10.0,
        transport: httpx.AsyncBaseTransport | None = None
    ):
        self._timeout = timeout
        self._transport = transport

    async def get_post(self, post_id: int) -> dict:

        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

        async with httpx.AsyncClient(
            timeout=self._timeout,
            transport=self._transport
        ) as client:

            response = await client.get(url)

            response.raise_for_status()

            return response.json()