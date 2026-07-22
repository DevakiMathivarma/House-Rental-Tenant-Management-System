import logging

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.house import House, HouseStatus
from app.models.payment import Payment
from app.models.tenant import Tenant
from app.models.user import UserRole


# logger
logger = logging.getLogger(__name__)


# dashboard report
def get_dashboard_report_service(current_user, db: Session):

    if current_user.role == UserRole.ADMIN:

        total_houses = db.query(House).count()

        available_houses = db.query(House).filter(
            House.availability_status == HouseStatus.AVAILABLE
        ).count()

        occupied_houses = db.query(House).filter(
            House.availability_status == HouseStatus.OCCUPIED
        ).count()

        active_tenants = db.query(Tenant).filter(
            Tenant.is_active == True
        ).count()

        inactive_tenants = db.query(Tenant).filter(
            Tenant.is_active == False
        ).count()

        total_payments = db.query(Payment).count()

    else:

        houses = db.query(House).filter(
            House.owner_id == current_user.id
        )

        house_ids = [house.id for house in houses.all()]

        total_houses = houses.count()

        available_houses = db.query(House).filter(
            House.owner_id == current_user.id,
            House.availability_status == HouseStatus.AVAILABLE
        ).count()

        occupied_houses = db.query(House).filter(
            House.owner_id == current_user.id,
            House.availability_status == HouseStatus.OCCUPIED
        ).count()

        active_tenants = db.query(Tenant).filter(
            Tenant.house_id.in_(house_ids),
            Tenant.is_active == True
        ).count()

        inactive_tenants = db.query(Tenant).filter(
            Tenant.house_id.in_(house_ids),
            Tenant.is_active == False
        ).count()

        total_payments = (
            db.query(Payment)
            .join(Tenant)
            .filter(Tenant.house_id.in_(house_ids))
            .count()
        )

    logger.info("Dashboard report generated successfully.")

    return {
        "message": "Dashboard report generated successfully.",
        "data": {
            "total_houses": total_houses,
            "available_houses": available_houses,
            "occupied_houses": occupied_houses,
            "active_tenants": active_tenants,
            "inactive_tenants": inactive_tenants,
            "total_payments": total_payments
        }
    }


# house report
def get_house_report_service(current_user, db: Session):

    if current_user.role == UserRole.ADMIN:

        houses = db.query(House).all()

    else:

        houses = db.query(House).filter(
            House.owner_id == current_user.id
        ).all()

    if not houses:
        logger.warning("No houses found.")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No houses found."
        )

    logger.info("House report generated successfully.")

    return {
        "message": "House report generated successfully.",
        "data": houses
    }


# tenant report
def get_tenant_report_service(current_user, db: Session):

    if current_user.role == UserRole.ADMIN:

        tenants = db.query(Tenant).all()

    else:

        tenants = (
            db.query(Tenant)
            .join(House)
            .filter(House.owner_id == current_user.id)
            .all()
        )

    if not tenants:
        logger.warning("No tenants found.")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No tenants found."
        )

    logger.info("Tenant report generated successfully.")

    return {
        "message": "Tenant report generated successfully.",
        "data": tenants
    }


# payment report
def get_payment_report_service(current_user, db: Session):

    if current_user.role == UserRole.ADMIN:

        payments = db.query(Payment).all()

    else:

        payments = (
            db.query(Payment)
            .join(Tenant)
            .join(House)
            .filter(House.owner_id == current_user.id)
            .all()
        )

    if not payments:
        logger.warning("No payments found.")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No payments found."
        )

    logger.info("Payment report generated successfully.")

    return {
        "message": "Payment report generated successfully.",
        "data": payments
    }