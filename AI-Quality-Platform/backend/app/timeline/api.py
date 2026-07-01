from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.db import get_db

from app.timeline.service import TimelineService

router = APIRouter(
    prefix="/timeline",
    tags=["Timeline"]
)


@router.get("")
def timeline(
    db: Session = Depends(get_db)
):

    return TimelineService.build(db)