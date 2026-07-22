import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture(scope="module")
def owner_token():

    # login owner
    response = client.post(
        "/auth/login",
        data={
            "username": "owner1@example.com",
            "password": "Owner@123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def test_create_house_success(owner_token):

    response = client.post(
        "/houses",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "house_name": "Green Villa",
            "address": "Chennai",
            "rent_amount": 15000,
            "house_type": "2BHK"
        }
    )

    assert response.status_code in [200, 201]

    data = response.json()

    assert data["message"] == "House created successfully."
    assert data["data"]["house_name"] == "Green Villa"


def test_create_duplicate_house(owner_token):

    response = client.post(
        "/houses",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "house_name": "Green Villa",
            "address": "Chennai",
            "rent_amount": 16000,
            "house_type": "2BHK"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "House name already exists."


def test_get_all_houses(owner_token):

    response = client.get(
        "/houses",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Houses retrieved successfully."
    assert isinstance(data["data"], list)


def test_get_house_by_id(owner_token):

    response = client.get(
        "/houses/1",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "House retrieved successfully."
    assert data["data"]["id"] == 1


def test_get_invalid_house(owner_token):

    response = client.get(
        "/houses/999",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "House not found."


def test_update_house(owner_token):

    response = client.put(
        "/houses/1",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "rent_amount": 18000
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "House updated successfully."
    assert data["data"]["rent_amount"] == 18000


def test_update_invalid_house(owner_token):

    response = client.put(
        "/houses/999",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "rent_amount": 20000
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "House not found."


def test_delete_house(owner_token):

    # create house to delete
    create_response = client.post(
        "/houses",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "house_name": "Delete House",
            "address": "Madurai",
            "rent_amount": 10000,
            "house_type": "1BHK"
        }
    )

    house_id = create_response.json()["data"]["id"]

    response = client.delete(
        f"/houses/{house_id}",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "House deleted successfully."


def test_delete_invalid_house(owner_token):

    response = client.delete(
        "/houses/999",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "House not found."