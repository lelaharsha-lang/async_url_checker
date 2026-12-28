from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_input_fields():
    response = client.post(
        "/tasks/",
        json={
            "title": "Test response filtering",
            "description": "Testing private fields",
            "completed": False,
        },
    )
    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert "title" in data
    assert "completed" in data

    assert "owner_id" not in data
    assert "internal_note" not in data
