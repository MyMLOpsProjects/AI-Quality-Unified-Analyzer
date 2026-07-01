from typing import List

from pydantic import BaseModel, Field


class AIAnalysis(BaseModel):

    summary: str = Field(
        description="Overall summary"
    )

    severity: str = Field(
        description="Low, Medium, High or Critical"
    )

    root_cause: str = Field(
        description="Most probable root cause"
    )

    recommendations: List[str] = Field(
        description="List of recommendations"
    )

    confidence: float = Field(
        ge=0,
        le=1,
        description="Confidence score"
    )