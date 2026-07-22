from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.payment import (
    PaymentCreate,
    PaymentUpdate,
    PaymentMessageResponse,
    PaymentListResponse
)
from app.schemas.common import MessageResponse
from app.services.payment_service import (
    create_payment_service,
    get_payments_service,
    get_payment_service,
    update_payment_service,
    delete_payment_service,
)
from app.utils.auth import get_current_active_user

router = APIRouter(
    prefix="/payments",
    tags=["Payment Management"]
)


# create payment
@router.post(
    "",
    response_model=PaymentMessageResponse,
    status_code=201
)
def create_payment(
    payment_data: PaymentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    return create_payment_service(
        payment_data,
        current_user,
        db
    )


# get all payments
@router.get(
    "",
    response_model=PaymentListResponse
)
def get_payments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    return get_payments_service(
        current_user,
        db
    )


# get payment by id
@router.get(
    "/{payment_id}",
    response_model=PaymentMessageResponse
)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    return get_payment_service(
        payment_id,
        current_user,
        db
    )


# update payment
@router.put(
    "/{payment_id}",
    response_model=PaymentMessageResponse
)
def update_payment(
    payment_id: int,
    payment_data: PaymentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    return update_payment_service(
        payment_id,
        payment_data,
        current_user,
        db
    )


# delete payment
@router.delete(
    "/{payment_id}",
    response_model=MessageResponse
)
def delete_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    return delete_payment_service(
        payment_id,
        current_user,
        db
    )