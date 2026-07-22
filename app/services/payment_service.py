import logging

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.house import House
from app.models.payment import Payment,PaymentStatus
from app.models.tenant import Tenant
from app.models.user import UserRole
from app.schemas.payment import PaymentCreate, PaymentUpdate


# logger
logger = logging.getLogger(__name__)


# create payment
def create_payment_service(
    payment_data: PaymentCreate,
    current_user,
    db: Session
):

    # check tenant exists
    tenant = db.query(Tenant).filter(
        Tenant.id == payment_data.tenant_id
    ).first()

    if not tenant:
        logger.warning(f"Tenant not found. Tenant ID: {payment_data.tenant_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found."
        )

    # check tenant active
    if not tenant.is_active:
        logger.warning(f"Tenant inactive. Tenant ID: {tenant.id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tenant is inactive."
        )

    # owner can create payment only for own tenant
    if current_user.role == UserRole.OWNER:

        house = db.query(House).filter(
            House.id == tenant.house_id
        ).first()

        if house.owner_id != current_user.id:
            logger.warning(f"Unauthorized payment creation. User ID: {current_user.id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized."
            )

    # tenant can create only own payment
    if current_user.role == UserRole.TENANT:

        if tenant.user_id != current_user.id:
            logger.warning(f"Unauthorized payment creation. User ID: {current_user.id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized."
            )

    # check duplicate payment month
    existing_payment = db.query(Payment).filter(
        Payment.tenant_id == payment_data.tenant_id,
        Payment.payment_month == payment_data.payment_month
    ).first()

    if existing_payment:
        logger.warning("Payment already exists for this month.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Payment already exists for this month."
        )

    # create payment
    payment = Payment(
    tenant_id=payment_data.tenant_id,
    payment_month=payment_data.payment_month,
    amount=payment_data.amount,
    payment_date=payment_data.payment_date,
    payment_method=payment_data.payment_method,
    payment_status=PaymentStatus.PAID
)

    db.add(payment)
    db.commit()
    db.refresh(payment)

    logger.info(f"Payment created successfully. Payment ID: {payment.id}")

    return {
        "message": "Payment created successfully.",
        "data": payment
    }


# get all payments
def get_payments_service(
    current_user,
    db: Session
):

    if current_user.role == UserRole.ADMIN:

        payments = db.query(Payment).all()

    elif current_user.role == UserRole.OWNER:

        payments = (
            db.query(Payment)
            .join(Tenant)
            .join(House)
            .filter(House.owner_id == current_user.id)
            .all()
        )

    else:

        tenant = db.query(Tenant).filter(
            Tenant.user_id == current_user.id
        ).first()

        payments = db.query(Payment).filter(
            Payment.tenant_id == tenant.id
        ).all()

    logger.info("Payments retrieved successfully.")

    return {
        "message": "Payments retrieved successfully.",
        "data": payments
    }


# get payment by id
def get_payment_service(
    payment_id: int,
    current_user,
    db: Session
):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        logger.warning(f"Payment not found. Payment ID: {payment_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found."
        )

    if current_user.role == UserRole.OWNER:

        house = db.query(House).join(Tenant).filter(
            Tenant.id == payment.tenant_id
        ).first()

        if house.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized."
            )

    if current_user.role == UserRole.TENANT:

        tenant = db.query(Tenant).filter(
            Tenant.user_id == current_user.id
        ).first()

        if payment.tenant_id != tenant.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized."
            )

    logger.info(f"Payment retrieved successfully. Payment ID: {payment.id}")

    return {
        "message": "Payment retrieved successfully.",
        "data": payment
    }


# update payment
def update_payment_service(
    payment_id: int,
    payment_data: PaymentUpdate,
    current_user,
    db: Session
):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        logger.warning(f"Payment not found. Payment ID: {payment_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found."
        )

    if current_user.role == UserRole.OWNER:

        house = db.query(House).join(Tenant).filter(
            Tenant.id == payment.tenant_id
        ).first()

        if house.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized."
            )

    update_data = payment_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(payment, key, value)

    db.commit()
    db.refresh(payment)

    logger.info(f"Payment updated successfully. Payment ID: {payment.id}")

    return {
        "message": "Payment updated successfully.",
        "data": payment
    }


# delete payment
def delete_payment_service(
    payment_id: int,
    current_user,
    db: Session
):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        logger.warning(f"Payment not found. Payment ID: {payment_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found."
        )

    if current_user.role == UserRole.OWNER:

        house = db.query(House).join(Tenant).filter(
            Tenant.id == payment.tenant_id
        ).first()

        if house.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized."
            )

    db.delete(payment)
    db.commit()

    logger.info(f"Payment deleted successfully. Payment ID: {payment.id}")

    return {
        "message": "Payment deleted successfully."
    }