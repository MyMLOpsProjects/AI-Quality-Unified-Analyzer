from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.investigation.service import InvestigationService

router = APIRouter(
    prefix="/investigation",
    tags=["Investigation"],
)


@router.post("/run")
def run_investigation(
    db: Session = Depends(get_db)
):
    return InvestigationService.run(db)