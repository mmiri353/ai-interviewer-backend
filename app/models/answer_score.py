from sqlalchemy import Column, Text, DateTime, ForeignKey, Numeric, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.db import Base


class AnswerScore(Base):
    __tablename__ = "answer_scores"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    answer_id = Column(UUID(as_uuid=True), ForeignKey("interview_answers.id", ondelete="CASCADE"), nullable=False, unique=True)

    technical_score = Column(Numeric(5, 2), nullable=False)
    completeness_score = Column(Numeric(5, 2), nullable=False)
    clarity_score = Column(Numeric(5, 2), nullable=False)
    relevance_score = Column(Numeric(5, 2), nullable=False)
    confidence_score = Column(Numeric(5, 2), nullable=False)
    overall_score = Column(Numeric(5, 2), nullable=False)

    feedback_summary = Column(Text, nullable=True)
    strengths = Column(Text, nullable=True)
    weaknesses = Column(Text, nullable=True)
    improvement_tip = Column(Text, nullable=True)

    scored_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        CheckConstraint("technical_score >= 0 AND technical_score <= 100", name="check_technical_score"),
        CheckConstraint("completeness_score >= 0 AND completeness_score <= 100", name="check_completeness_score"),
        CheckConstraint("clarity_score >= 0 AND clarity_score <= 100", name="check_clarity_score"),
        CheckConstraint("relevance_score >= 0 AND relevance_score <= 100", name="check_relevance_score"),
        CheckConstraint("confidence_score >= 0 AND confidence_score <= 100", name="check_confidence_score"),
        CheckConstraint("overall_score >= 0 AND overall_score <= 100", name="check_overall_score"),
    )