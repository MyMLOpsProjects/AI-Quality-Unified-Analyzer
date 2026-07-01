from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import Text

from app.database.base import Base


class AndroidLog(Base):

    __tablename__ = "android_logs"

    id = Column(Integer, primary_key=True)

    timestamp = Column(String)

    pid = Column(String)

    tid = Column(String)

    level = Column(String)

    tag = Column(String)

    message = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )