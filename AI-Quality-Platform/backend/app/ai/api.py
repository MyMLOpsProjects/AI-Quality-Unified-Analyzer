from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.ai.service import AIService
from app.logs.service import LogService

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/analyze")
def analyze(db: Session = Depends(get_db)):
    """
    Analyze the latest Android error logs using AI.
    """

    # Get error logs from database
    error_logs = LogService.get_errors(db)

    if not error_logs:
        return {
            "success": False,
            "message": "No error logs found. Please collect logs first."
        }

    # Build prompt from latest errors
    prompt = "\n".join(
        [
            f"[{log.timestamp}] "
            f"{log.level}/{log.tag}: "
            f"{log.message}"
            for log in error_logs[:50]
        ]
    )

    ai = AIService()

    result = ai.analyze(prompt)

    return {
        "success": True,
        "analysis": result.model_dump()
    }