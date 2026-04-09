from sqlalchemy import Column, String, Text, Integer, DateTime, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.db import Base


class InterviewAnswer(Base):
    __tablename__ = "interview_answers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("interview_sessions.id", ondelete="CASCADE"), nullable=False)
    question_id = Column(UUID(as_uuid=True), ForeignKey("interview_questions.id", ondelete="CASCADE"), nullable=False)
    answer_mode = Column(String(20), nullable=False)
    answer_text = Column(Text, nullable=True)
    transcript_text = Column(Text, nullable=True)
    audio_url = Column(Text, nullable=True)
    duration_seconds = Column(Integer, nullable=True)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        UniqueConstraint("question_id", name="one_answer_per_question"),
        CheckConstraint("answer_mode IN ('text', 'voice')", name="check_answer_mode"),
        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds >= 0",
            name="check_duration_seconds_nonnegative",
        ),
        CheckConstraint(
            "answer_text IS NOT NULL OR transcript_text IS NOT NULL OR audio_url IS NOT NULL",
            name="answer_content_check",
        ),
    )