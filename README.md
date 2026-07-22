# House Rental & Tenant Management System

## Overview

The House Rental & Tenant Management System is a RESTful API built using **FastAPI**, **SQLAlchemy**, and **SQLite**. It enables administrators, house owners, and tenants to manage rental properties, tenant registrations, rental payments, and reports through secure JWT-based authentication and role-based access control.

---

## Features

* JWT Authentication
* Role-Based Authorization (Admin, Owner, Tenant)
* House Management
* Tenant Management
* Payment Management
* Dashboard & Reports
* Input Validation using Pydantic
* SQLAlchemy ORM
* Logging
* Soft Delete Support
* Interactive Swagger API Documentation

---

## Tech Stack

* Python 3.10+
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* JWT Authentication
* Passlib (Password Hashing)
* Uvicorn

---

## Project Structure

```text
app/
├── models/
├── routes/
├── schemas/
├── services/
├── utils/
├── db.py
└── main.py

logs/

tests/

requirements.txt
README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd House-Rental-Tenant-Management-System
```

### 2. Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Default Admin Credentials

| Email                                         | Password  |
| --------------------------------------------- | --------- |
| [admin@example.com](mailto:admin@example.com) | Admin@123 |

The default admin account is created automatically when the application starts for the first time.

---

## Authentication Flow

1. Login as Admin.
2. Register House Owners.
3. Login as Owner.
4. Create Houses.
5. Register Tenants.
6. Login as Tenant.
7. Make Rental Payments.
8. View Reports.

---

## API Modules

### Authentication

* Register Owner
* Login

### House

* Create House
* Get All Houses
* Get House By ID
* Update House
* Delete House

### Tenant

* Register Tenant
* Get All Tenants
* Get Tenant By ID
* Update Tenant
* Delete Tenant

### Payment

* Create Payment
* Get All Payments
* Get Payment By ID
* Update Payment
* Delete Payment

### Reports

* Dashboard Report
* House Report
* Tenant Report
* Payment Report

---

## Running Tests

Run all tests

```bash
pytest
```

Run with verbose output

```bash
pytest -v
```

Run a specific test file

```bash
pytest tests/test_auth.py
pytest tests/test_house.py
pytest tests/test_tenant.py
pytest tests/test_payment.py
```

---

## Logging

Application logs are stored in:

```text
logs/app.log
```

---

## Security

* JWT Authentication
* Password Hashing using Passlib
* Role-Based Access Control
* Request Validation using Pydantic

---

## Roles

### Admin

* Register Owners
* View all Houses
* View all Tenants
* View all Payments
* View Reports

### Owner

* Manage Houses
* Register and Manage Tenants
* View Payments
* View Reports

### Tenant

* Login
* View Own Payments
* Create Payments
* Update Own Payments

---

## Database

Default database:

```text
SQLite
```

Database tables include:

* users
* houses
* tenants
* payments

---

