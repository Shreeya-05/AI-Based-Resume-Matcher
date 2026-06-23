# End-to-End Test Cases

## Purpose

This document defines end-to-end test cases for the AI-Based Resume Skill Matcher system.

These test cases validate the complete flow across:

- Streamlit frontend
- FastAPI backend
- NLP matching logic
- SQLite persistence

## Scope

The test cases cover:

- Application launch
- User input handling
- Resume and job description analysis
- API response behavior
- UI result rendering
- Error handling
- Database persistence

## Preconditions

Before executing the test cases, ensure the following:

1. Python dependencies are installed from `requirements.txt`.
2. The FastAPI backend is running on `http://127.0.0.1:8000`.
3. The Streamlit frontend is running.
4. The SQLite database file is writable.
5. The frontend is using the correct API URL.

## Test Environment

- OS: Windows
- Frontend: Streamlit
- Backend: FastAPI
- Database: SQLite
- API Endpoint: `POST /analyze`
- Health Endpoint: `GET /health`

## Sample Test Data

### Resume Sample A

```text
Experienced Python developer with hands-on experience in FastAPI, SQL, Streamlit, Git, and data analysis. Built APIs, dashboards, and automation tools for internal business teams.
```

### Job Description Sample A

```text
We are looking for a Python developer with FastAPI, SQL, Docker, Azure, and communication skills. Experience with API development and analytics tools is preferred.
```

### Resume Sample B

```text
Front-end developer with HTML, CSS, JavaScript, React, and UI design experience. Built responsive web apps and collaborated with cross-functional teams.
```

### Job Description Sample B

```text
Seeking a data engineer with Python, SQL, ETL, Airflow, Spark, and cloud deployment experience.
```

## End-to-End Test Cases

| Test Case ID | Scenario | Preconditions | Steps | Expected Result |
|---|---|---|---|---|
| E2E-01 | Verify backend health endpoint | FastAPI server is running | 1. Open browser or API client. 2. Call `GET /health`. | Response status is `200`. Response body contains `{ "status": "ok" }`. |
| E2E-02 | Verify Streamlit UI loads successfully | Streamlit server is running | 1. Open the Streamlit application URL. 2. Observe the page. | Page loads without error. Resume textarea, job description textarea, and `Analyze Match` button are visible. |
| E2E-03 | Successful end-to-end analysis with partial skill match | Backend and frontend are running | 1. Enter Resume Sample A. 2. Enter Job Description Sample A. 3. Click `Analyze Match`. | Match score is displayed. Matched skills include `python`, `fastapi`, and `sql`. Missing skills include `docker` and `azure`. Suggestions are shown. Timestamp is shown. |
| E2E-04 | Successful end-to-end analysis with low match | Backend and frontend are running | 1. Enter Resume Sample B. 2. Enter Job Description Sample B. 3. Click `Analyze Match`. | Match score is low compared to E2E-03. Few or no matched skills appear. Missing skills list is larger. Suggestions indicate resume improvement or alignment gaps. |
| E2E-05 | Validation when both input fields are empty | Streamlit server is running | 1. Open the UI. 2. Leave both textareas empty. 3. Click `Analyze Match`. | Error message appears stating that both the resume and job description are required. No API call result is rendered. |
| E2E-06 | Validation when only resume is provided | Streamlit server is running | 1. Enter resume text. 2. Leave job description empty. 3. Click `Analyze Match`. | Error message appears. No analysis result is displayed. |
| E2E-07 | Validation when only job description is provided | Streamlit server is running | 1. Leave resume empty. 2. Enter job description text. 3. Click `Analyze Match`. | Error message appears. No analysis result is displayed. |
| E2E-08 | API handles invalid short payload | FastAPI server is running | 1. Send `POST /analyze` with `resume_text` and `job_description` shorter than 20 characters. | API returns validation error response. Request is rejected and no success payload is returned. |
| E2E-09 | Frontend behavior when backend is unavailable | Stop FastAPI server or point UI to a bad API URL | 1. Open Streamlit app. 2. Enter valid resume and job description. 3. Click `Analyze Match`. | UI shows API failure message instructing the user to start FastAPI or verify `RESUME_MATCHER_API_URL`. |
| E2E-10 | Missing skills are visually highlighted | Backend and frontend are running | 1. Execute E2E-03. 2. Observe the `Missing Skills` section. | Missing skills are rendered as red chips. Matched skills are rendered separately in green chips. |
| E2E-11 | Suggestions are displayed for detected skill gaps | Backend and frontend are running | 1. Execute E2E-03 or E2E-04. 2. Review the `Suggestions` section. | One or more suggestions are listed. Suggestions are relevant to missing skills or low similarity. |
| E2E-12 | Analysis is persisted to SQLite after success | Backend and frontend are running | 1. Execute a successful analysis. 2. Open the SQLite database. 3. Query the `analyses` table. | A new row is created with `resume_text`, `job_description`, `match_score`, `semantic_similarity`, `matched_skills`, `missing_skills`, `suggestions`, and `created_at`. |
| E2E-13 | Multiple analyses can be performed consecutively | Backend and frontend are running | 1. Run E2E-03. 2. Without refreshing the app, change the inputs. 3. Run another analysis. | Second result is displayed successfully. SQLite contains multiple analysis records. |
| E2E-14 | Special characters and formatted text do not break analysis | Backend and frontend are running | 1. Paste resume text containing punctuation, commas, hyphens, and line breaks. 2. Paste a formatted job description with bullets or symbols. 3. Click `Analyze Match`. | API processes the text successfully. UI displays analysis without crashing. |
| E2E-15 | High overlap produces strong match score | Backend and frontend are running | 1. Use a resume and job description with very similar technical content. 2. Click `Analyze Match`. | Match score is comparatively high. Matched skills list is strong. Missing skills list is short or empty. |

## Detailed Test Case Format

### E2E-03: Successful analysis with partial skill match

**Objective**

Validate the primary business flow from UI input to stored analysis result.

**Steps**

1. Launch the backend.
2. Launch the Streamlit frontend.
3. Paste Resume Sample A into the `Resume Input` field.
4. Paste Job Description Sample A into the `Job Description` field.
5. Click `Analyze Match`.

**Expected Results**

1. A match score is displayed as a percentage.
2. A progress bar is shown.
3. Matched skills include overlapping items such as `python`, `fastapi`, and `sql`.
4. Missing skills include role requirements not found in the resume, such as `docker` and `azure`.
5. Suggestions are generated for improvement.
6. A timestamp confirms the analysis was saved.
7. A new row is inserted in the SQLite database.

### E2E-09: Backend unavailable

**Objective**

Verify the UI handles backend connection failures gracefully.

**Steps**

1. Stop the FastAPI backend.
2. Open the Streamlit app.
3. Enter valid resume text.
4. Enter valid job description text.
5. Click `Analyze Match`.

**Expected Results**

1. No application crash occurs.
2. Streamlit shows an error message.
3. The message indicates that the FastAPI server should be started or the API URL should be checked.

### E2E-12: SQLite persistence validation

**Objective**

Verify that successful analysis results are stored in the database.

**Steps**

1. Run one successful analysis.
2. Open the SQLite database file `data/resume_matcher.db` using a SQLite client.
3. Run:

```sql
SELECT id, created_at, match_score, semantic_similarity
FROM analyses
ORDER BY id DESC;
```

**Expected Results**

1. At least one new record appears.
2. The latest row corresponds to the recent analysis.
3. Values are present for score and similarity.

## Suggested Execution Order

Run the tests in this order for efficient validation:

1. E2E-01
2. E2E-02
3. E2E-03
4. E2E-10
5. E2E-11
6. E2E-12
7. E2E-13
8. E2E-05
9. E2E-06
10. E2E-07
11. E2E-08
12. E2E-09
13. E2E-14
14. E2E-04
15. E2E-15

## Exit Criteria

The end-to-end flow can be considered validated when:

- All critical test cases pass
- No UI crash occurs during normal or error scenarios
- API validation works correctly
- Results are rendered accurately
- SQLite persistence is confirmed

## Notes

- Match scores may vary slightly depending on the input text.
- Skill detection depends on the current predefined skill catalog in the matcher.
- For demonstration purposes, manual verification of displayed skills and suggestions is acceptable.