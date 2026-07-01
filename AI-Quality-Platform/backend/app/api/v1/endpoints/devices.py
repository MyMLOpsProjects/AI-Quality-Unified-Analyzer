from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.db import get_db

from app.schemas.device import (
    DeviceCreate,
    DeviceResponse
)

from app.services.device_service import DeviceService

router = APIRouter(
    prefix="/devices",
    tags=["Devices"]
)


@router.post(
    "",
    response_model=DeviceResponse
)
def create_device(
    device: DeviceCreate,
    db: Session = Depends(get_db)
):

    return DeviceService.create_device(db, device)


@router.get(
    "",
    response_model=list[DeviceResponse]
)
def get_devices(
    db: Session = Depends(get_db)
):

    return DeviceService.get_devices(db)


@router.get(
    "/{device_id}",
    response_model=DeviceResponse
)
def get_device(
    device_id: int,
    db: Session = Depends(get_db)
):

    device = DeviceService.get_device(db, device_id)

    if not device:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    return device


@router.delete("/{device_id}")
def delete_device(
    device_id: int,
    db: Session = Depends(get_db)
):

    device = DeviceService.delete_device(db, device_id)

    if not device:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    return {"message": "Device deleted successfully"}