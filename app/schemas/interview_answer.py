from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class InterviewAnswerCreate(BaseModel):
    session_id: UUID
    question_id: UUID
    answer_mode: str
    answer_text: str | None = None
    transcript_text: str | None = None
    audio_url: str | None = None
    duration_seconds: int | None = None


class InterviewAnswerResponse(BaseModel):
    id: UUID
    session_id: UUID
    question_id: UUID
    answer_mode: str
    answer_text: str | None
    transcript_text: str | None
    audio_url: str | None
    duration_seconds: int | None
    submitted_at: datetime

    class Config:
        from_attributes = True