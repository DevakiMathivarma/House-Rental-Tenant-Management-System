from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.house import (
    HouseCreate,
    HouseUpdate,
    HouseMessageResponse,
    HouseListResponse,
)
from app.schemas.common import MessageResponse
from app.services.house_service import (
    create_house_service,
    get_houses_service,
    get_house_service,
    update_house_service,
    delete_house_service,
)
from app.utils.permissions import admin_or_owner_required

router = APIRouter(
    prefix="/houses",
    tags=["House Management"]
)


# create house
@router.post(
    "",
    response_model=HouseMessageResponse,
    status_code=201
)
def create_house(
    house_data: HouseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return create_house_service(house_data, current_user, db)


# get all houses
@router.get(
    "",
    response_model=HouseListResponse
)
def get_houses(
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_houses_service(current_user, db)


# get house by id
@router.get(
    "/{house_id}",
    response_model=HouseMessageResponse
)
def get_house(
    house_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return get_house_service(house_id, current_user, db)


# update house
@router.put(
    "/{house_id}",
    response_model=HouseMessageResponse
)
def update_house(
    house_id: int,
    house_data: HouseUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return update_house_service(house_id, house_data, current_user, db)


# delete house
@router.delete(
    "/{house_id}",
    response_model=MessageResponse
)
def delete_house(
    house_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_owner_required)
):
    return delete_house_service(house_id, current_user, db)