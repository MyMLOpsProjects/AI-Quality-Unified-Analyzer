from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DeviceBase(BaseModel):
    serial_number: str
    device_name: str
    manufacturer: str | None = None
    android_version: str | None = None
    sdk: str | None = None
    build_number: str | None = None
    battery: int | None = None
    status: str = "Connected"


class DeviceCreate(DeviceBase):
    pass


class DeviceResponse(DeviceBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)