from __future__ import annotations

import math
import re
from collections import OrderedDict

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILL_CATALOG = [
    "python",
    "java",
    "c++",
    "c#",
    "sql",
    "sqlite",
    "postgresql",
    "mysql",
    "nosql",
    "mongodb",
    "fastapi",
    "flask",
    "django",
    "streamlit",
    "rest api",
    "graphql",
    "html",
    "css",
    "javascript",
    "typescript",
    "react",
    "angular",
    "vue",
    "node.js",
    "pandas",
    "numpy",
    "scikit-learn",
    "machine learning",
    "deep learning",
    "nlp",
    "natural language processing",
    "data analysis",
    "data visualization",
    "power bi",
    "tableau",
    "excel",
    "aws",
    "azure",
    "gcp",
    "docker",
    "kubernetes",
    "git",
    "github",
    "ci/cd",
    "linux",
    "agile",
    "scrum",
    "problem solving",
    "communication",
    "leadership",
    "project management",
    "statistics",
    "data engineering",
    "etl",
    "spark",
    "hadoop",
    "airflow",
    "tensorflow",
    "pytorch",
    "llm",
    "prompt engineering",
]


TOKEN_PATTERN = re.compile(r"[a-zA-Z][a-zA-Z+#./-]+")


def normalize_text(text: str) -> str:
    normalized = text.casefold()
    normalized = normalized.replace("nodejs", "node.js")
    normalized = normalized.replace("nlp", "natural language processing")
    normalized = normalized.replace("ml", "machine learning")
    return normalized


def extract_skills(text: str) -> list[str]:
    normalized_text = normalize_text(text)
    detected_skills: list[str] = []

    for skill in SKILL_CATALOG:
        escaped_skill = re.escape(skill)
        if re.search(rf"(?<!\w){escaped_skill}(?!\w)", normalized_text):
            detected_skills.append(skill)

    return sorted(OrderedDict.fromkeys(detected_skills))


def extract_keywords(text: str, limit: int = 12) -> list[str]:
    tokens = [token.casefold() for token in TOKEN_PATTERN.findall(text)]
    filtered = [
        token
        for token in tokens
        if token not in ENGLISH_STOP_WORDS and len(token) > 2 and not token.isdigit()
    ]

    scores: dict[str, int] = {}
    for token in filtered:
        scores[token] = scores.get(token, 0) + 1

    ranked = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    return [token for token, _ in ranked[:limit]]


def compute_semantic_similarity(resume_text: str, job_description: str) -> float:
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    matrix = vectorizer.fit_transform([resume_text, job_description])
    similarity = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(float(similarity), 4)


def create_suggestions(missing_skills: list[str], semantic_similarity: float) -> list[str]:
    suggestions: list[str] = []

    if missing_skills:
        top_missing = ", ".join(missing_skills[:5])
        suggestions.append(f"Add project evidence or experience bullets for: {top_missing}.")

    if semantic_similarity < 0.35:
        suggestions.append(
            "Rewrite the summary section so it mirrors the job description's domain terms and priorities."
        )

    if len(missing_skills) >= 3:
        suggestions.append(
            "Highlight measurable outcomes tied to the missing skills, such as delivery time, scale, or business impact."
        )

    if not suggestions:
        suggestions.append("Your resume is strongly aligned; refine wording and quantify recent accomplishments.")

    return suggestions


def analyze_resume_match(resume_text: str, job_description: str) -> dict[str, object]:
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    if not job_skills:
        job_skills = set(extract_keywords(job_description))

    matched_skills = sorted(resume_skills & job_skills)
    missing_skills = sorted(job_skills - resume_skills)

    semantic_similarity = compute_semantic_similarity(resume_text, job_description)
    skill_coverage = len(matched_skills) / max(len(job_skills), 1)
    weighted_score = (0.7 * skill_coverage) + (0.3 * semantic_similarity)
    match_score = min(100, max(0, math.floor(weighted_score * 100)))

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": create_suggestions(missing_skills, semantic_similarity),
        "semantic_similarity": semantic_similarity,
    }
