# AI-Based Resume Skill Matcher

## Overview

AI-Based Resume Skill Matcher is a full-stack application that compares a candidate's resume with a job description and returns practical hiring-fit insights.

The system produces:

- Match Score in percentage
- Matched Skills
- Missing Skills
- Suggestions for improvement

The project is designed as a compact end-to-end implementation for academic work, portfolio demonstrations, mini-project submissions, and interview discussions.

## Objectives

- Accept resume text and job description text from a simple user interface
- Analyze overlap between candidate skills and required skills
- Estimate overall similarity between the two documents
- Highlight skill gaps clearly
- Store each analysis result in SQLite for future review

## Technology Stack

- Frontend: Streamlit
- Backend API: FastAPI
- AI/NLP Module: Rule-based skill extraction with TF-IDF semantic similarity
- Database: SQLite
- Language: Python 3.11+

## Key Features

- Simple text-based input for resume and job description
- One-click analysis through the `Analyze Match` button
- Match percentage calculation
- Automatic extraction of matched and missing skills
- Suggestions to improve the resume for better role alignment
- Persistent storage of analysis history in SQLite
- Clean UI with missing skills highlighted in red

## System Architecture

The project follows a 4-layer architecture.

1. Frontend Layer
   Streamlit collects the resume and job description, sends them to the API, and displays the results.

2. Backend Layer
   FastAPI exposes REST endpoints, validates request payloads, triggers analysis, and returns structured JSON.

3. AI/NLP Processing Layer
   The matching engine extracts skills from both inputs, computes semantic similarity, and generates suggestions.

4. Database Layer
   SQLite stores the analysis input and output for persistence.

```mermaid
flowchart LR
    A[Streamlit Frontend] --> B[FastAPI Backend]
    B --> C[Skill Extraction Engine]
    B --> D[TF-IDF Similarity Engine]
    C --> E[Score and Suggestion Builder]
    D --> E
    E --> F[(SQLite Database)]
    E --> A
```

## Project Structure

```text
.
|-- frontend/
|   `-- app.py
|-- resume_matcher/
|   |-- __init__.py
|   |-- api.py
|   |-- database.py
|   |-- matcher.py
|   `-- schemas.py
|-- .gitignore
|-- README.md
`-- requirements.txt
```

## Module Description

### `frontend/app.py`

- Builds the Streamlit user interface
- Accepts resume input and job description input
- Calls the FastAPI endpoint
- Displays score, skills, and suggestions
- Highlights missing skills in red chips

### `resume_matcher/api.py`

- Creates the FastAPI application
- Exposes `/health` and `/analyze`
- Initializes the database on startup
- Returns validated response objects using Pydantic models

### `resume_matcher/matcher.py`

- Maintains a skill catalog
- Extracts skill matches from text
- Computes semantic similarity using TF-IDF and cosine similarity
- Builds the final weighted score
- Generates suggestions based on detected gaps

### `resume_matcher/database.py`

- Creates the SQLite database and `analyses` table
- Saves analysis requests and results
- Centralizes database connection handling

### `resume_matcher/schemas.py`

- Defines request and response models
- Validates inbound text lengths and response shape

## Technical Details

## 1. Input Validation

The API expects both `resume_text` and `job_description` to be present and at least 20 characters long. This prevents accidental empty or incomplete requests.

## 2. Skill Extraction Strategy

The system uses a predefined skill catalog that includes common technical and professional skills such as:

- Python
- FastAPI
- SQL
- Streamlit
- Machine Learning
- NLP
- Docker
- Azure
- Communication
- Leadership

The text is normalized to improve matching accuracy. For example:

- `nodejs` becomes `node.js`
- `ml` becomes `machine learning`
- `nlp` becomes `natural language processing`

The matcher scans the normalized text and extracts detected skills from both the resume and the job description.

## 3. Similarity Calculation

The project uses `TfidfVectorizer` from scikit-learn with unigram and bigram features.

It then calculates cosine similarity between the resume and job description vectors.

The output is a semantic similarity score between `0` and `1`.

## 4. Match Score Formula

The final score is a weighted combination of:

- Skill coverage: 70%
- Semantic similarity: 30%

Formula:

$$
  ext{Match Score} = \left(0.7 \times \text{Skill Coverage} + 0.3 \times \text{Semantic Similarity}\right) \times 100
$$

Where:

$$
  ext{Skill Coverage} = \frac{\text{Matched Skills Count}}{\text{Job Skills Count}}
$$

The final result is converted to an integer percentage.

## 5. Suggestion Generation

Suggestions are generated based on:

- Missing skills
- Low semantic similarity
- Number of gaps detected

Examples:

- Add project evidence for missing technologies
- Rewrite the summary section to mirror job terms
- Quantify achievements related to required skills

## 6. Database Design

SQLite stores each analysis inside the `analyses` table.

Columns:

- `id`
- `created_at`
- `resume_text`
- `job_description`
- `match_score`
- `semantic_similarity`
- `matched_skills`
- `missing_skills`
- `suggestions`

The lists are stored as JSON strings for simplicity.

## API Details

### `GET /health`

Used to verify that the backend is running.

Example response:

```json
{
  "status": "ok"
}
```

### `POST /analyze`

Runs the matching process and stores the result.

Request body:

```json
{
  "resume_text": "Experienced Python developer with FastAPI and SQL experience...",
  "job_description": "Looking for a Python developer with FastAPI, SQL, Docker, and Azure skills..."
}
```

Example response:

```json
{
  "match_score": 78,
  "matched_skills": ["fastapi", "python", "sql"],
  "missing_skills": ["azure", "docker"],
  "suggestions": [
    "Add project evidence or experience bullets for: azure, docker."
  ],
  "semantic_similarity": 0.63,
  "created_at": "2026-06-23T12:00:00+00:00"
}
```

## Process Flow

The following steps describe how the application works from input to output.

1. The user opens the Streamlit app.
2. The user pastes resume text into the first textarea.
3. The user pastes the job description into the second textarea.
4. The user clicks `Analyze Match`.
5. Streamlit sends a `POST` request to the FastAPI `/analyze` endpoint.
6. FastAPI validates the payload using Pydantic.
7. The matcher extracts skills from both texts.
8. The matcher computes TF-IDF vectors and cosine similarity.
9. The backend calculates matched skills, missing skills, suggestions, and final score.
10. The result is saved to SQLite.
11. The response is returned to Streamlit.
12. The UI displays the analysis to the user.

```mermaid
sequenceDiagram
    participant U as User
    participant S as Streamlit UI
    participant A as FastAPI API
    participant M as Matcher Engine
    participant D as SQLite DB

    U->>S: Paste resume and job description
    U->>S: Click Analyze Match
    S->>A: POST /analyze
    A->>M: Run analysis
    M-->>A: Score, skills, suggestions
    A->>D: Save analysis
    D-->>A: Saved record
    A-->>S: JSON response
    S-->>U: Display results
```

  ## Data Flow Diagram

  ### DFD Level 0

  This level shows the major external entity, the core system, and the primary data movement.

  ```mermaid
  flowchart LR
    U[User] -->|Resume text and job description| SYS[Resume Skill Matcher System]
    SYS -->|Match score, matched skills, missing skills, suggestions| U
  ```

  ### DFD Level 1

  This level shows how data moves through the frontend, backend, NLP engine, and database.

  ```mermaid
  flowchart LR
    U[User]
    F[Streamlit Frontend]
    A[FastAPI Backend]
    V[Request Validation]
    M[Matching Engine]
    S[Skill Extraction]
    T[TF-IDF and Cosine Similarity]
    G[Score and Suggestion Generator]
    D[(SQLite Database)]

    U -->|Paste resume and job description| F
    F -->|POST /analyze| A
    A --> V
    V --> M
    M --> S
    M --> T
    S --> G
    T --> G
    G -->|Save analysis result| D
    G -->|Return analysis payload| A
    A -->|JSON response| F
    F -->|Show score and insights| U
  ```

  ### DFD Level 2 for Analysis Engine

  This level focuses on the internal steps of the matching process.

  ```mermaid
  flowchart TD
    I1[Resume Text]
    I2[Job Description]
    N1[Normalize Text]
    E1[Extract Resume Skills]
    E2[Extract Job Skills]
    C1[Compute Skill Overlap]
    C2[Compute Semantic Similarity]
    C3[Calculate Weighted Score]
    C4[Generate Suggestions]
    O1[Final Analysis Result]

    I1 --> N1
    I2 --> N1
    N1 --> E1
    N1 --> E2
    E1 --> C1
    E2 --> C1
    I1 --> C2
    I2 --> C2
    C1 --> C3
    C2 --> C3
    C1 --> C4
    C2 --> C4
    C3 --> O1
    C4 --> O1
  ```

## Setup and Run Instructions

1. Create a virtual environment.
2. Activate the virtual environment.
3. Install dependencies.
4. Start the FastAPI backend.
5. Start the Streamlit frontend.

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run backend:

```powershell
python -m uvicorn resume_matcher.api:app --reload
```

Run frontend:

```powershell
python -m streamlit run frontend/app.py
```

Using `python -m ...` is more reliable on Windows because it avoids shell launcher and PATH issues.

## Configuration

- Default API URL used by Streamlit: `http://127.0.0.1:8000/analyze`
- Optional environment variable: `RESUME_MATCHER_API_URL`
- SQLite database file: `data/resume_matcher.db`

## Advantages of This Approach

- Fast to build and easy to explain
- Clear separation of frontend, backend, NLP, and database
- Works locally without cloud dependencies
- Good for demo, learning, and interview presentation
- Easy to extend with advanced NLP or LLM-based scoring later

## Current Limitations

- Skill extraction depends on a predefined catalog
- No file upload support yet for PDF or DOCX resumes
- No authentication or user management
- SQLite is suitable for local use, not high concurrency production workloads
- Similarity scoring is lightweight and not based on transformer embeddings

## Future Enhancements

- Resume upload support for PDF and DOCX
- Admin dashboard for analysis history
- Role-based skill catalogs
- Embedding-based semantic matching
- LLM-generated resume rewrite suggestions
- Export results to PDF
- Candidate ranking across multiple resumes

## Interview Q&A

### 1. What problem does this project solve?

This project reduces manual effort in resume screening by comparing a candidate resume with a job description and returning a clear fit score, matching skills, missing skills, and improvement suggestions.

### 2. Why did you choose Streamlit for the frontend?

I chose Streamlit because it allows fast UI development in Python. For this project, that reduced complexity and kept the focus on the matching logic instead of frontend infrastructure.

### 3. Why did you choose FastAPI for the backend?

FastAPI is lightweight, fast, and well suited for REST APIs. It also provides request validation through Pydantic, which helped enforce clean input rules for resume and job description text.

### 4. Why is this an AI-based project even though it does not use an LLM?

It uses NLP techniques such as text normalization, skill extraction, TF-IDF vectorization, and cosine similarity. Those are still AI and NLP methods because the system analyzes language data and makes scoring decisions from it.

### 5. How does the end-to-end workflow operate?

The user enters resume text and job description text in Streamlit. The frontend sends both to the FastAPI `/analyze` endpoint. The backend validates the payload, runs the matching engine, stores the result in SQLite, and returns the response to the UI.

### 6. How are skills extracted from the text?

The system uses a predefined skill catalog and scans normalized text for those skills. This provides deterministic skill detection for common technical and soft-skill keywords.

### 7. Why did you use a predefined skill catalog?

It makes the first version predictable, easy to test, and easy to explain. It also keeps runtime fast and avoids the complexity of training a custom extraction model.

### 8. How is semantic similarity calculated?

The project uses `TfidfVectorizer` to convert the resume and job description into vectors, then computes cosine similarity between those vectors. That gives a numeric estimate of how similar the two texts are.

### 9. Why combine skill matching and semantic similarity?

Skill matching captures explicit requirement overlap, while semantic similarity captures broader alignment in wording and context. Using both gives a more balanced result than using only one metric.

### 10. How is the final match score computed?

The score is a weighted combination of skill coverage and semantic similarity. Skill coverage contributes 70 percent and semantic similarity contributes 30 percent, then the result is converted into a percentage score.

### 11. Why is skill coverage weighted more heavily than semantic similarity?

In resume screening, exact required skills usually matter more than general thematic similarity. A candidate can write in similar terms to the job description but still miss important tools or technologies.

### 12. How are suggestions generated?

Suggestions are generated from missing skills and low semantic similarity. For example, if key skills are missing, the system recommends adding project evidence or resume bullets related to those skills.

### 13. Why did you use SQLite?

SQLite is simple, embedded, and easy to set up for a local project. It is a good choice for demos, prototypes, and student projects where full database infrastructure would be unnecessary.

### 14. What data is stored in the database?

The system stores the input texts, match score, semantic similarity, matched skills, missing skills, suggestions, and the analysis timestamp.

### 15. How does the project handle invalid input?

FastAPI and Pydantic validate the request body. Both `resume_text` and `job_description` must be present and at least 20 characters long, otherwise the API returns a validation error.

### 16. What are the main strengths of this implementation?

The implementation is modular, easy to understand, fast to run locally, and cleanly separated into frontend, backend, NLP, and database layers. That makes it suitable for demos and further extension.

### 17. What are the main limitations of this version?

The main limitations are the fixed skill catalog, lightweight similarity model, lack of file upload support, and the use of SQLite instead of a production-grade shared database.

### 18. How would you improve accuracy in the next version?

I would add resume parsing for structured sections, improve skill extraction with named entity recognition or embeddings, and use transformer-based semantic similarity instead of only TF-IDF.

### 19. How would you make this project production-ready?

I would replace SQLite with PostgreSQL, replace Streamlit with a production frontend framework if needed, add authentication, implement monitoring, add input sanitization for uploads, and move to a durable deployment architecture.

### 20. Why is the project architecture important in interviews?

The architecture shows that the system is not just a script. It demonstrates layered design, API boundaries, persistence, UI integration, and the separation of business logic from presentation logic.

### 21. What happens when no skills are detected in the job description?

The backend falls back to extracting top keywords from the job description. That prevents the system from failing completely when the exact job skills do not match the predefined catalog.

### 22. How does the project support future AI enhancements?

The matching logic is isolated in its own module, so the current rule-based and TF-IDF approach can be replaced later with embeddings, a vector database, or LLM-based recommendation logic without rewriting the whole app.

### 23. What testing approach would you use for this system?

I would combine API tests for `/health` and `/analyze`, validation tests for error scenarios, UI smoke tests for the Streamlit flow, and persistence tests for SQLite writes.

### 24. If an interviewer asks why this is useful in industry, what is the answer?

This type of system can help recruiters and hiring teams speed up early candidate screening, identify skill gaps quickly, and create more consistent evaluation criteria.

## Summary

This project demonstrates how to build a practical AI/NLP application using Python, Streamlit, FastAPI, and SQLite. It is simple enough to understand quickly, while still showing solid architecture, API design, text processing, persistence, and UI integration.
