import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "gemma3:12b"


def generate_interview_questions(role_title: str, interview_type: str, difficulty: str, resume_text: str | None):
    prompt = f"""
You are an expert technical interviewer.

Generate exactly 5 interview questions for this candidate.

Role: {role_title}
Interview type: {interview_type}
Difficulty: {difficulty}

Candidate resume/context:
{resume_text if resume_text else "No resume provided."}

Rules:
- Return only the questions
- One question per line
- No numbering explanation before or after
- Keep them realistic and role-specific
"""

    response = requests.post(
        OLLAMA_URL,


        json={
    "model": MODEL_NAME,
    "prompt": prompt,
    "stream": False,
    "options": {
        "temperature": 0.9   # more randomness
    }
},
        # json={
        #     "model": MODEL_NAME,
        #     "prompt": prompt,
        #     "stream": False
        # },
        timeout=120
    )

    response.raise_for_status()
    data = response.json()
    raw_output = data["response"]

    questions = [
        line.strip("- ").strip()
        for line in raw_output.splitlines()
        if line.strip()
    ]

    return questions[:5]



import json
import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "gemma3:12b"


def generate_interview_questions(role_title: str, interview_type: str, difficulty: str, resume_text: str | None):
    prompt = f"""
You are an expert technical interviewer.

Generate exactly 5 interview questions for this candidate.

Role: {role_title}
Interview type: {interview_type}
Difficulty: {difficulty}

Candidate resume/context:
{resume_text if resume_text else "No resume provided."}

Rules:
- Return only the questions
- One question per line
- No numbering explanation before or after
- Keep them realistic and role-specific
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.8
            }
        },
        timeout=120
    )

    response.raise_for_status()
    data = response.json()
    raw_output = data["response"]

    questions = [
        line.strip("- ").strip()
        for line in raw_output.splitlines()
        if line.strip()
    ]

    return questions[:5]


def score_interview_answer(question_text: str, answer_text: str):
    prompt = f"""
You are an expert interview evaluator.

Score the candidate answer using this rubric from 0 to 100:
- technical_score
- completeness_score
- clarity_score
- relevance_score
- confidence_score
- overall_score

Also provide:
- feedback_summary
- strengths
- weaknesses
- improvement_tip

Question:
{question_text}

Candidate Answer:
{answer_text}

Return ONLY valid JSON in this exact format:
{{
  "technical_score": 0,
  "completeness_score": 0,
  "clarity_score": 0,
  "relevance_score": 0,
  "confidence_score": 0,
  "overall_score": 0,
  "feedback_summary": "string",
  "strengths": "string",
  "weaknesses": "string",
  "improvement_tip": "string"
}}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0.2
            }
        },
        timeout=120
    )

    response.raise_for_status()
    data = response.json()
    raw_output = data["response"]

    return json.loads(raw_output)