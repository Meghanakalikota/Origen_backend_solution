import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.anyio
async def test_crud_flow():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Create
        r = await ac.post("/api/v1/items", json={"name": "alpha", "description": "first"})
        assert r.status_code == 201
        item = r.json()
        item_id = item["id"]

        # Get
        r = await ac.get(f"/api/v1/items/{item_id}")
        assert r.status_code == 200
        assert r.json()["name"] == "alpha"

        # List
        r = await ac.get("/api/v1/items", params={"q": "alp", "page": 1, "size": 10})
        assert r.status_code == 200
        payload = r.json()
        assert payload["meta"]["total"] >= 1
        assert len(payload["data"]) >= 1

        # Update
        r = await ac.patch(f"/api/v1/items/{item_id}", json={"description": "changed"})
        assert r.status_code == 200
        assert r.json()["description"] == "changed"

        # Delete
        r = await ac.delete(f"/api/v1/items/{item_id}")
        assert r.status_code == 204

        # Not found
        r = await ac.get(f"/api/v1/items/{item_id}")
        assert r.status_code == 404
