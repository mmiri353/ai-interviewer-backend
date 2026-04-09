from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.interview_answer import InterviewAnswer
from app.models.interview_question import InterviewQuestion
from app.models.interview_session import InterviewSession
from app.schemas.interview_answer import InterviewAnswerCreate, InterviewAnswerResponse

router = APIRouter(tags=["answers"])


@router.post("/answers", response_model=InterviewAnswerResponse)
def create_answer(payload: InterviewAnswerCreate, db: Session = Depends(get_db)):
    session = db.query(InterviewSession).filter(InterviewSession.id == payload.session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    question = db.query(InterviewQuestion).filter(InterviewQuestion.id == payload.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    if question.session_id != payload.session_id:
        raise HTTPException(status_code=400, detail="Question does not belong to this session")

    existing_answer = db.query(InterviewAnswer).filter(InterviewAnswer.question_id == payload.question_id).first()
    if existing_answer:
        raise HTTPException(status_code=400, detail="Answer already exists for this question")

    answer = InterviewAnswer(
        session_id=payload.session_id,
        question_id=payload.question_id,
        answer_mode=payload.answer_mode,
        answer_text=payload.answer_text,
        transcript_text=payload.transcript_text,
        audio_url=payload.audio_url,
        duration_seconds=payload.duration_seconds,
    )

    db.add(answer)
    db.commit()
    db.refresh(answer)

    return answer