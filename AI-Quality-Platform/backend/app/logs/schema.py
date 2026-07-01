from datetime import datetime

from pydantic import BaseModel, ConfigDict


class LogResponse(BaseModel):

    id: int

    timestamp: str

    pid: str

    tid: str

    level: str

    tag: str

    message: str

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)