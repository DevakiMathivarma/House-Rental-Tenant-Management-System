import logging
import os

from fastapi import FastAPI

from app.db import Base, SessionLocal, engine
from app.models.user import User, UserRole
from app.routes import auth, house, payment, reports, tenant
from app.utils.auth import hash_password


# create logs directory
os.makedirs("logs", exist_ok=True)

# logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# create fastapi app
app = FastAPI(
    title="House Rental & Tenant Management System",
    version="1.0.0"
)


# create default admin
def create_default_admin():

    db = SessionLocal()

    try:

        admin = db.query(User).filter(
            User.role == UserRole.ADMIN
        ).first()

        if not admin:

            admin = User(
                name="System Admin",
                email="admin@example.com",
                password=hash_password("Admin@123"),
                role=UserRole.ADMIN,
                is_active=True
            )

            db.add(admin)
            db.commit()

            logger.info("Default admin created successfully.")

        else:

            logger.info("Default admin already exists.")

    finally:
        db.close()


# startup event
@app.on_event("startup")
def startup():

    Base.metadata.create_all(bind=engine)

    logger.info("Database tables created successfully.")

    create_default_admin()

    logger.info("Application started successfully.")


# root endpoint
@app.get("/")
def root():

    logger.info("Root endpoint accessed.")

    return {
        "message": "House Rental & Tenant Management System API"
    }


# include routers
app.include_router(auth.router)
app.include_router(house.router)
app.include_router(tenant.router)
app.include_router(payment.router)
app.include_router(reports.router)