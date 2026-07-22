import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.db import SessionLocal
from app.models.user import User, UserRole
from app.utils.auth import hash_password

client = TestClient(app)


@pytest.fixture(scope="module")
def db():
    db = SessionLocal()
    yield db
    db.close()


@pytest.fixture(scope="module")
def admin_user(db: Session):
    admin = db.query(User).filter(
        User.email == "admin_test@example.com"
    ).first()

    if not admin:
        admin = User(
            name="Admin Test",
            email="admin_test@example.com",
            password=hash_password("Admin@123"),
            role=UserRole.ADMIN,
            is_active=True
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)

    return admin


@pytest.fixture(scope="module")
def admin_token(admin_user):

    response = client.post(
        "/auth/login",
        data={
            "username": "admin_test@example.com",
            "password": "Admin@123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def test_admin_login_success():

    response = client.post(
        "/auth/login",
        data={
            "username": "admin_test@example.com",
            "password": "Admin@123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_admin_login_invalid_password():

    response = client.post(
        "/auth/login",
        data={
            "username": "admin_test@example.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def test_admin_login_invalid_email():

    response = client.post(
        "/auth/login",
        data={
            "username": "invalid@example.com",
            "password": "Admin@123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def test_register_owner_success(admin_token):

    response = client.post(
        "/auth/register",
        headers={
            "Authorization": f"Bearer {admin_token}"
        },
        json={
            "name": "Owner One",
            "email": "owner1@example.com",
            "password": "Owner@123"
        }
    )

    assert response.status_code in [200, 201]

    data = response.json()

    assert data["message"] == "Owner registered successfully."
    assert data["data"]["email"] == "owner1@example.com"


def test_register_owner_duplicate_email(admin_token):

    response = client.post(
        "/auth/register",
        headers={
            "Authorization": f"Bearer {admin_token}"
        },
        json={
            "name": "Duplicate Owner",
            "email": "owner1@example.com",
            "password": "Owner@123"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists."


def test_owner_login_success():

    response = client.post(
        "/auth/login",
        data={
            "username": "owner1@example.com",
            "password": "Owner@123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_owner_login_invalid_password():

    response = client.post(
        "/auth/login",
        data={
            "username": "owner1@example.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401