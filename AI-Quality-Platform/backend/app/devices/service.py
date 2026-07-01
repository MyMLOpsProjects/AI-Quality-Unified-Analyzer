from sqlalchemy.orm import Session

from app.devices.adb_service import ADBService
from app.devices.repository import DeviceRepository


class DeviceService:

    @staticmethod
    def discover(db: Session):

        devices = []

        serials = ADBService.get_connected_devices()

        for serial in serials:

            info = ADBService.get_device_info(serial)

            device = DeviceRepository.upsert(db, info)

            devices.append(device)

        return devices