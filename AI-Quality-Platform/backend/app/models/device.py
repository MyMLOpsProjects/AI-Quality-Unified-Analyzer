from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String

from app.database.base import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)

    serial_number = Column(String, unique=True, nullable=False, index=True)

    device_name = Column(String, nullable=False)

    manufacturer = Column(String)

    android_version = Column(String)

    sdk = Column(String)

    build_number = Column(String)

    battery = Column(Integer)

    status = Column(String, default="Connected")

    created_at = Column(DateTime, default=datetime.utcnow)