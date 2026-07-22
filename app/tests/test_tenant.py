import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture(scope="module")
def owner_token():

    response = client.post(
        "/auth/login",
        data={
            "username": "owner1@example.com",
            "password": "Owner@123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def test_register_tenant_success(owner_token):

    response = client.post(
        "/tenants",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "name": "Rahul Kumar",
            "email": "rahul@gmail.com",
            "password": "Rahul@123",
            "house_id": 2,
            "phone": "9876543210",
            "aadhaar_number": "123456789012",
            "move_in_date": "2026-07-20",
            "agreement_end_date": "2027-07-19"
        }
    )

    assert response.status_code in [200, 201]

    data = response.json()

    assert data["message"] == "Tenant registered successfully."
    assert data["data"]["phone"] == "9876543210"


def test_register_duplicate_email(owner_token):

    response = client.post(
        "/tenants",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "password": "Rahul@123",
            "house_id": 3,
            "phone": "9999999999",
            "aadhaar_number": "123456789099",
            "move_in_date": "2026-07-20",
            "agreement_end_date": "2027-07-19"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists."


def test_register_duplicate_aadhaar(owner_token):

    response = client.post(
        "/tenants",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "name": "Kumar",
            "email": "kumar@gmail.com",
            "password": "Kumar@123",
            "house_id": 3,
            "phone": "8888888888",
            "aadhaar_number": "123456789012",
            "move_in_date": "2026-07-20",
            "agreement_end_date": "2027-07-19"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Aadhaar number already exists."


def test_get_all_tenants(owner_token):

    response = client.get(
        "/tenants",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Tenants retrieved successfully."
    assert isinstance(data["data"], list)


def test_get_tenant_by_id(owner_token):

    response = client.get(
        "/tenants/1",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Tenant retrieved successfully."
    assert data["data"]["id"] == 1


def test_get_invalid_tenant(owner_token):

    response = client.get(
        "/tenants/999",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Tenant not found."


def test_update_tenant(owner_token):

    response = client.put(
        "/tenants/1",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "phone": "9999999999"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Tenant updated successfully."
    assert data["data"]["phone"] == "9999999999"


def test_update_invalid_tenant(owner_token):

    response = client.put(
        "/tenants/999",
        headers={
            "Authorization": f"Bearer {owner_token}"
        },
        json={
            "phone": "8888888888"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Tenant not found."


def test_delete_tenant(owner_token):

    response = client.delete(
        "/tenants/1",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Tenant deleted successfully."


def test_delete_invalid_tenant(owner_token):

    response = client.delete(
        "/tenants/999",
        headers={
            "Authorization": f"Bearer {owner_token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Tenant not found."