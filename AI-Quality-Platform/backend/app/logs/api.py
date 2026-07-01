from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.db import get_db

from app.logs.service import LogService
from app.logs.schema import LogResponse

router = APIRouter(
    prefix="/logs",
    tags=["Android Logs"]
)


@router.post("/collect")
def collect_logs(
    db: Session = Depends(get_db)
):

    count = LogService.collect(db)

    return {
        "logs_saved": count
    }

@router.get("", response_model=list[LogResponse])
def get_logs(
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return LogService.get_logs(db, limit)


@router.get("/errors", response_model=list[LogResponse])
def get_errors(
    db: Session = Depends(get_db)
):
    return LogService.get_errors(db)


@router.get("/warnings", response_model=list[LogResponse])
def get_warnings(
    db: Session = Depends(get_db)
):
    return LogService.get_warnings(db)


@router.get("/search", response_model=list[LogResponse])
def search_logs(
    tag: str,
    db: Session = Depends(get_db)
):
    return LogService.search_tag(db, tag)


@router.get("/stats")
def statistics(
    db: Session = Depends(get_db)
):
    stats = LogService.stats(db)

    return {
        level: count
        for level, count in stats
    }