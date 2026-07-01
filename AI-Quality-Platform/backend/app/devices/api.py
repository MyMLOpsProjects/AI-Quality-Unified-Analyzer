from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.devices.service import DeviceService

from app.schemas.device import DeviceResponse

router = APIRouter(
    prefix="/android",
    tags=["Android"]
)


@router.get(
    "/devices",
    response_model=list[DeviceResponse]
)
def discover_devices(
    db: Session = Depends(get_db)
):
    return DeviceService.discover(db)