from sqlalchemy.orm import Session

from app.database.crud.device_crud import DeviceCRUD
from app.schemas.device import DeviceCreate


class DeviceService:

    @staticmethod
    def create_device(db: Session, device: DeviceCreate):
        return DeviceCRUD.create(db, device)

    @staticmethod
    def get_devices(db: Session):
        return DeviceCRUD.get_all(db)

    @staticmethod
    def get_device(db: Session, device_id: int):
        return DeviceCRUD.get_by_id(db, device_id)

    @staticmethod
    def delete_device(db: Session, device_id: int):
        return DeviceCRUD.delete(db, device_id)