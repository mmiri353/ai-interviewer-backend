from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import test_db_connection
from app.routes.sessions import router as sessions_router
from app.routes.resume import router as resumes_router
from app.routes.questions import router as questions_router
from app.routes.answers import router as answers_router
from app.routes.answer_scores import router as answer_scores_router
from app.routes.reports import router as reports_router

app = FastAPI(title="AI Interviewer Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Backend is running"}


@app.get("/health/db")
def health_db():
    test_db_connection()
    return {"message": "Database connection successful"}


app.include_router(sessions_router)
app.include_router(resumes_router)
app.include_router(questions_router)
app.include_router(answers_router)
app.include_router(answer_scores_router)
app.include_router(reports_router)