from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.interview_answer import InterviewAnswer
from app.models.interview_question import InterviewQuestion
from app.models.answer_score import AnswerScore
from app.schemas.answer_score import AnswerScoreResponse
from app.services.ollama_service import score_interview_answer

router = APIRouter(tags=["scores"])


@router.post("/answers/{answer_id}/score", response_model=AnswerScoreResponse)
def score_answer(answer_id: str, db: Session = Depends(get_db)):
    answer = db.query(InterviewAnswer).filter(InterviewAnswer.id == answer_id).first()
    if not answer:
        raise HTTPException(status_code=404, detail="Answer not found")

    existing_score = db.query(AnswerScore).filter(AnswerScore.answer_id == answer.id).first()
    if existing_score:
        return existing_score

    question = db.query(InterviewQuestion).filter(InterviewQuestion.id == answer.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    answer_text = answer.answer_text or answer.transcript_text
    if not answer_text:
        raise HTTPException(status_code=400, detail="No answer text available for scoring")

    result = score_interview_answer(
        question_text=question.question_text,
        answer_text=answer_text,
    )

    score = AnswerScore(
        answer_id=answer.id,
        technical_score=result["technical_score"],
        completeness_score=result["completeness_score"],
        clarity_score=result["clarity_score"],
        relevance_score=result["relevance_score"],
        confidence_score=result["confidence_score"],
        overall_score=result["overall_score"],
        feedback_summary=result.get("feedback_summary"),
        strengths=result.get("strengths"),
        weaknesses=result.get("weaknesses"),
        improvement_tip=result.get("improvement_tip"),
    )

    db.add(score)
    db.commit()
    db.refresh(score)

    return score