import asyncio

import httpx

URLS = [
    "https://google.com",
    "https://youtube.com",
    "https://github.com",
    "https://python.org",
    "https://example.com",
]


async def check_url(
    client: httpx.AsyncClient, url: str, semaphore: asyncio.semaphore
) -> dict:
    async with semaphore:
        try:
            response = await client.get(url)
            result = {
                "url": url,
                "status_code": response.status_code,
                "is_online": response.is_success,
                "error": None,
            }
            return result
        except httpx.TimeoutException:
            result = {
                "url": url,
                "status_code": None,
                "is_online": False,
                "error": "Request timeout error",
            }
            return result
        except httpx.HTTPError as error:
            result = {
                "url": url,
                "status_code": None,
                "is_online": False,
                "error": str(error),
            }
            return result


async def main():
    semaphore = asyncio.Semaphore(3)
    timeout = httpx.Timeout(10)
    async with httpx.AsyncClient(follow_redirects=True, timeout=timeout) as client:
        tasks = [check_url(client, url, semaphore) for url in URLS]
        results = await asyncio.gather(*tasks)
        for result in results:
            print(result)


asyncio.run(main())
