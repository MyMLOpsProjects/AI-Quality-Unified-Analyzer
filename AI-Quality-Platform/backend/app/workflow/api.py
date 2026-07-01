from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.workflow.service import WorkflowService

router = APIRouter(
    prefix="/workflow",
    tags=["Workflow"]
)


@router.post("/run")
def run_workflow(
    db: Session = Depends(get_db)
):

    return WorkflowService.run(db)