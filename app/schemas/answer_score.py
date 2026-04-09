from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class AnswerScoreResponse(BaseModel):
    id: UUID
    answer_id: UUID
    technical_score: float
    completeness_score: float
    clarity_score: float
    relevance_score: float
    confidence_score: float
    overall_score: float
    feedback_summary: str | None
    strengths: str | None
    weaknesses: str | None
    improvement_tip: str | None
    scored_at: datetime

    class Config:
        from_attributes = True