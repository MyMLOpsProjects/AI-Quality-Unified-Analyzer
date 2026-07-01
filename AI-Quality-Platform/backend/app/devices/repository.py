from sqlalchemy.orm import Session

from app.models.device import Device


class DeviceRepository:

    @staticmethod
    def upsert(db: Session, info: dict):

        device = (
            db.query(Device)
            .filter(Device.serial_number == info["serial"])
            .first()
        )

        if device:

            device.device_name = info["model"]
            device.manufacturer = info["manufacturer"]
            device.android_version = info["android_version"]
            device.sdk = info["sdk"]
            device.battery = info["battery"]
            device.status = "Connected"

        else:

            device = Device(
                serial_number=info["serial"],
                device_name=info["model"],
                manufacturer=info["manufacturer"],
                android_version=info["android_version"],
                sdk=info["sdk"],
                battery=info["battery"],
                status="Connected"
            )

            db.add(device)

        db.commit()
        db.refresh(device)

        return device