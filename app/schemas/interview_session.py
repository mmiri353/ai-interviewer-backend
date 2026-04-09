from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class InterviewSessionCreate(BaseModel):
    role_title: str
    interview_type: str
    difficulty: str
    user_id: UUID | None = None
    resume_id: UUID | None = None


class InterviewSessionResponse(BaseModel):
    id: UUID
    user_id: UUID | None
    resume_id: UUID | None
    role_title: str
    interview_type: str
    difficulty: str
    status: str
    started_at: datetime | None
    ended_at: datetime | None
    created_at: datetime

    class Config:
        from_attributes = True