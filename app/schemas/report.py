from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class QuestionAnswerScoreItem(BaseModel):
    question_id: UUID
    question_text: str
    sequence_number: int
    answer_id: UUID | None = None
    answer_text: str | None = None
    answer_mode: str | None = None
    submitted_at: datetime | None = None

    technical_score: float | None = None
    completeness_score: float | None = None
    clarity_score: float | None = None
    relevance_score: float | None = None
    confidence_score: float | None = None
    overall_score: float | None = None

    feedback_summary: str | None = None
    strengths: str | None = None
    weaknesses: str | None = None
    improvement_tip: str | None = None


class SessionReportResponse(BaseModel):
    session_id: UUID
    role_title: str
    interview_type: str
    difficulty: str
    status: str
    created_at: datetime

    overall_interview_score: float | None
    total_questions: int
    answered_questions: int
    scored_answers: int

    strengths_summary: list[str]
    weaknesses_summary: list[str]
    improvement_tips_summary: list[str]

    items: list[QuestionAnswerScoreItem]