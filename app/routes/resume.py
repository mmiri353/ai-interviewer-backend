from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.resume import Resume
from app.schemas.resume import ResumeCreate, ResumeResponse

router = APIRouter(prefix="/resumes", tags=["resumes"])


@router.post("", response_model=ResumeResponse)
def create_resume(payload: ResumeCreate, db: Session = Depends(get_db)):
    resume = Resume(
        user_id=payload.user_id,
        file_name=payload.file_name,
        file_url=payload.file_url,
        raw_text=payload.raw_text,
        parsed_json=payload.parsed_json,
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return resume