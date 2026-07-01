from sqlalchemy.orm import Session

from app.models.device import Device
from app.schemas.device import DeviceCreate


class DeviceCRUD:

    @staticmethod
    def create(db: Session, device: DeviceCreate):

        obj = Device(**device.model_dump())

        db.add(obj)
        db.commit()
        db.refresh(obj)

        return obj

    @staticmethod
    def get_all(db: Session):
        return db.query(Device).all()

    @staticmethod
    def get_by_id(db: Session, device_id: int):
        return (
            db.query(Device)
            .filter(Device.id == device_id)
            .first()
        )

    @staticmethod
    def delete(db: Session, device_id: int):

        device = (
            db.query(Device)
            .filter(Device.id == device_id)
            .first()
        )

        if device:
            db.delete(device)
            db.commit()

        return device