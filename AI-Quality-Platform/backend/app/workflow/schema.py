from pydantic import BaseModel


class WorkflowResponse(BaseModel):

    success: bool

    device: dict | None = None

    logs_collected: int = 0

    evidence: dict | None = None

    investigation: dict | None = None