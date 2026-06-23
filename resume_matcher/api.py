from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import initialize_database, save_analysis
from .matcher import analyze_resume_match
from .schemas import AnalysisResponse, AnalyzeRequest


app = FastAPI(
    title="AI Resume Skill Matcher API",
    description="Compares resume content against job descriptions and returns fit insights.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event() -> None:
    initialize_database()


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/analyze", response_model=AnalysisResponse)
def analyze_match(request: AnalyzeRequest) -> AnalysisResponse:
    analysis = analyze_resume_match(request.resume_text, request.job_description)
    created_at = save_analysis(analysis, request.resume_text, request.job_description)
    return AnalysisResponse(**analysis, created_at=created_at)
