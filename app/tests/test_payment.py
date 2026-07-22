import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture(scope="module")
def tenant_token():

    response = client.post(
        "/auth/login",
        data={
            "username": "rahul@gmail.com",
            "password": "Rahul@123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def test_create_payment_success(tenant_token):

    response = client.post(
        "/payments",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        },
        json={
            "tenant_id": 1,
            "payment_month": "July-2026",
            "amount": 15000,
            "payment_date": "2026-07-22",
            "payment_method": "UPI"
        }
    )

    assert response.status_code in [200, 201]

    data = response.json()

    assert data["message"] == "Payment created successfully."
    assert data["data"]["payment_month"] == "July-2026"
    assert data["data"]["amount"] == 15000


def test_duplicate_payment_month(tenant_token):

    response = client.post(
        "/payments",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        },
        json={
            "tenant_id": 1,
            "payment_month": "July-2026",
            "amount": 15000,
            "payment_date": "2026-07-22",
            "payment_method": "UPI"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Payment already exists for this month."


def test_get_all_payments(tenant_token):

    response = client.get(
        "/payments",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Payments retrieved successfully."
    assert isinstance(data["data"], list)


def test_get_payment_by_id(tenant_token):

    response = client.get(
        "/payments/1",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Payment retrieved successfully."
    assert data["data"]["id"] == 1


def test_get_invalid_payment(tenant_token):

    response = client.get(
        "/payments/999",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Payment not found."


def test_update_payment(tenant_token):

    response = client.put(
        "/payments/1",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        },
        json={
            "amount": 17000,
            "payment_method": "Bank Transfer"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Payment updated successfully."
    assert data["data"]["amount"] == 17000


def test_update_invalid_payment(tenant_token):

    response = client.put(
        "/payments/999",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        },
        json={
            "amount": 20000
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Payment not found."


def test_delete_payment(tenant_token):

    response = client.delete(
        "/payments/1",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Payment deleted successfully."


def test_delete_invalid_payment(tenant_token):

    response = client.delete(
        "/payments/999",
        headers={
            "Authorization": f"Bearer {tenant_token}"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Payment not found."