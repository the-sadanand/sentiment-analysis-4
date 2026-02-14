import pytest
from httpx import AsyncClient

from backend.main import app


@pytest.mark.asyncio
async def test_health_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get("/api/health")

    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert "services" in data


@pytest.mark.asyncio
async def test_get_posts_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get("/api/posts")

    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_sentiment_distribution_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get("/api/sentiment/distribution")

    assert resp.status_code == 200
    data = resp.json()
    assert "positive" in data
    assert "negative" in data
    assert "neutral" in data


@pytest.mark.asyncio
async def test_sentiment_aggregate_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get("/api/sentiment/aggregate")

    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
