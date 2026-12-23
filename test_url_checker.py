import asyncio

import httpx
import pytest
import respx

from url_checker import check_url


@pytest.mark.asyncio
async def test_successfull_url():
    url = "https://example.com"
    with respx.mock:
        respx.get(url).mock(return_value=httpx.Response(200))
        async with httpx.AsyncClient() as client:
            result = await check_url(
                client=client, url=url, semaphore=asyncio.Semaphore(3)
            )
    assert result["status_code"] == 200
    assert result["is_online"] is True
    assert result["error"] is None


@pytest.mark.asyncio
async def test_timeouterror():
    url = "https://example.com"
    with respx.mock:
        respx.get(url).mock(side_effect=httpx.TimeoutException("timed-out"))
        async with httpx.AsyncClient() as client:
            result = await check_url(client, url, asyncio.Semaphore(3))
    assert result["is_online"] is False
    assert result["error"] == "Request timeout error"


@pytest.mark.asyncio
async def test_server_exception():
    url = "https://example.com"
    with respx.mock:
        respx.get(url).mock(return_value=httpx.Response(500))
        async with httpx.AsyncClient() as client:
            result = await check_url(client, url, asyncio.Semaphore(3))
    assert result["status_code"] == 500
    assert result["is_online"] is False


@pytest.mark.asyncio
async def test_server_exceptions():
    url = "https://example.com"
    with respx.mock:
        respx.get(url).mock(side_effect=httpx.ConnectError("connection error"))
        async with httpx.AsyncClient() as client:
            result = await check_url(client, url, asyncio.Semaphore(3))
    assert result["status_code"] is None
    assert result["is_online"] is False
    assert result["error"] == "connection error"
