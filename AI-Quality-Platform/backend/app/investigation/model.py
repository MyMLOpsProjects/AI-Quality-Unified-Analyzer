from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.base import Base

class Investigation(Base):

    __tablename__ = "investigations"

    id = Column(Integer, primary_key=True, index=True)

    investigation_id = Column(
        String,
        unique=True,
        nullable=False,
    )

    device_serial = Column(String)

    status = Column(String)

    evidence_path = Column(String)

    started_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    completed_at = Column(
        DateTime,
        nullable=True,
    )