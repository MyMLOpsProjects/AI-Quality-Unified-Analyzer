from pydantic import BaseModel


class InvestigationResult(BaseModel):

    device: str

    evidence_folder: str

    log_count: int

    ai_summary: str

    status: str