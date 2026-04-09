from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class InterviewQuestionResponse(BaseModel):
    id: UUID
    session_id: UUID
    question_text: str
    question_type: str
    sequence_number: int
    difficulty_level: str | None
    created_at: datetime

    class Config:
        from_attributes = True