from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.interview_session import InterviewSession
from app.models.interview_question import InterviewQuestion
from app.models.interview_answer import InterviewAnswer
from app.models.answer_score import AnswerScore
from app.schemas.report import SessionReportResponse, QuestionAnswerScoreItem

router = APIRouter(tags=["reports"])


@router.get("/sessions/{session_id}/report", response_model=SessionReportResponse)
def get_session_report(session_id: str, db: Session = Depends(get_db)):
    session = db.query(InterviewSession).filter(InterviewSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    questions = (
        db.query(InterviewQuestion)
        .filter(InterviewQuestion.session_id == session.id)
        .order_by(InterviewQuestion.sequence_number.asc())
        .all()
    )

    items = []
    score_values = []
    strengths_summary = []
    weaknesses_summary = []
    improvement_tips_summary = []

    for question in questions:
        answer = (
            db.query(InterviewAnswer)
            .filter(InterviewAnswer.question_id == question.id)
            .first()
        )

        score = None
        if answer:
            score = (
                db.query(AnswerScore)
                .filter(AnswerScore.answer_id == answer.id)
                .first()
            )

        if score:
            score_values.append(float(score.overall_score))

            if score.strengths:
                strengths_summary.append(score.strengths)

            if score.weaknesses:
                weaknesses_summary.append(score.weaknesses)

            if score.improvement_tip:
                improvement_tips_summary.append(score.improvement_tip)

        item = QuestionAnswerScoreItem(
            question_id=question.id,
            question_text=question.question_text,
            sequence_number=question.sequence_number,
            answer_id=answer.id if answer else None,
            answer_text=(answer.answer_text or answer.transcript_text) if answer else None,
            answer_mode=answer.answer_mode if answer else None,
            submitted_at=answer.submitted_at if answer else None,
            technical_score=float(score.technical_score) if score else None,
            completeness_score=float(score.completeness_score) if score else None,
            clarity_score=float(score.clarity_score) if score else None,
            relevance_score=float(score.relevance_score) if score else None,
            confidence_score=float(score.confidence_score) if score else None,
            overall_score=float(score.overall_score) if score else None,
            feedback_summary=score.feedback_summary if score else None,
            strengths=score.strengths if score else None,
            weaknesses=score.weaknesses if score else None,
            improvement_tip=score.improvement_tip if score else None,
        )

        items.append(item)

    overall_interview_score = (
        round(sum(score_values) / len(score_values), 2) if score_values else None
    )

    answered_questions = sum(1 for item in items if item.answer_id is not None)
    scored_answers = sum(1 for item in items if item.overall_score is not None)

    return SessionReportResponse(
        session_id=session.id,
        role_title=session.role_title,
        interview_type=session.interview_type,
        difficulty=session.difficulty,
        status=session.status,
        created_at=session.created_at,
        overall_interview_score=overall_interview_score,
        total_questions=len(items),
        answered_questions=answered_questions,
        scored_answers=scored_answers,
        strengths_summary=strengths_summary,
        weaknesses_summary=weaknesses_summary,
        improvement_tips_summary=improvement_tips_summary,
        items=items,
    )