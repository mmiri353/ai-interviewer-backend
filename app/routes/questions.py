from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.db import get_db
from app.models.interview_session import InterviewSession
from app.models.resume import Resume
from app.models.interview_question import InterviewQuestion
from app.schemas.interview_question import InterviewQuestionResponse
from app.services.ollama_service import generate_interview_questions

router = APIRouter(prefix="/sessions", tags=["questions"])


@router.post("/{session_id}/questions/generate", response_model=list[InterviewQuestionResponse])
def generate_questions_for_session(session_id: UUID, db: Session = Depends(get_db)):
    session = db.query(InterviewSession).filter(InterviewSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    existing_questions = (
        db.query(InterviewQuestion)
        .filter(InterviewQuestion.session_id == session_id)
        .order_by(InterviewQuestion.sequence_number.asc())
        .all()
    )

    if existing_questions:
        return existing_questions

    resume_text = None
    if session.resume_id:
        resume = db.query(Resume).filter(Resume.id == session.resume_id).first()
        if resume:
            resume_text = resume.raw_text

    generated_questions = generate_interview_questions(
        role_title=session.role_title,
        interview_type=session.interview_type,
        difficulty=session.difficulty,
        resume_text=resume_text,
    )

    if not generated_questions:
        raise HTTPException(status_code=500, detail="No questions were generated")

    saved_questions = []

    for index, question_text in enumerate(generated_questions, start=1):
        question = InterviewQuestion(
            session_id=session.id,
            question_text=question_text,
            question_type=session.interview_type,
            sequence_number=index,
            difficulty_level=session.difficulty,
        )
        db.add(question)
        saved_questions.append(question)

    db.commit()

    for question in saved_questions:
        db.refresh(question)

    return saved_questions


