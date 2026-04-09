from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.db import get_db
from app.models.interview_session import InterviewSession
from app.schemas.interview_session import (
    InterviewSessionCreate,
    InterviewSessionResponse,
)

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.post("", response_model=InterviewSessionResponse)
def create_session(payload: InterviewSessionCreate, db: Session = Depends(get_db)):
    session = InterviewSession(
        user_id=payload.user_id,
        resume_id=payload.resume_id,
        role_title=payload.role_title,
        interview_type=payload.interview_type,
        difficulty=payload.difficulty,
        status="pending",
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


@router.get("/{session_id}", response_model=InterviewSessionResponse)
def get_session(session_id: UUID, db: Session = Depends(get_db)):
    session = (
        db.query(InterviewSession)
        .filter(InterviewSession.id == session_id)
        .first()
    )

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return session