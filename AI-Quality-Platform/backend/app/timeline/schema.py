from datetime import datetime

from pydantic import BaseModel


class TimelineEvent(BaseModel):

    timestamp: str

    level: str

    tag: str

    event: str

    confidence: float