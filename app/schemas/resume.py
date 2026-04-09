from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class ResumeCreate(BaseModel):
    file_name: str
    file_url: str
    user_id: UUID | None = None
    raw_text: str | None = None
    parsed_json: dict | None = None


class ResumeResponse(BaseModel):
    id: UUID
    file_name: str
    file_url: str
    user_id: UUID | None
    raw_text: str | None
    parsed_json: dict | None
    uploaded_at: datetime

    class Config:
        from_attributes = True