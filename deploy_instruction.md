# Deploy Instructions

## Repository

GitHub repository created for this project:

- `vxk644-sw/AI_Resume_Skill_Matcher`
- URL: `https://github.com/vxk644-sw/AI_Resume_Skill_Matcher`

## Important Deployment Reality

This project uses:

- Streamlit for the frontend
- FastAPI for the backend
- SQLite for persistence

Vercel is a good fit for the FastAPI API, but it is **not a good fit for hosting the Streamlit frontend as-is**.

There is also a second limitation:

- SQLite on Vercel is not durable for production because the filesystem is ephemeral in serverless environments.

That means the current project can be deployed in the following practical way:

1. Deploy the **FastAPI backend** on Vercel.
2. Deploy the **Streamlit frontend** on Streamlit Community Cloud, Render, or another Python app host.
3. Point the frontend to the Vercel backend URL using `RESUME_MATCHER_API_URL`.

## What Was Added for Vercel

The project now includes:

- `api/index.py` as the Vercel Python entry point
- `vercel.json` for backend routing
- configurable database path support through `RESUME_MATCHER_DATABASE_PATH`

On Vercel, if no database path is configured, the app will fall back to:

```text
/tmp/resume_matcher.db
```

This allows the backend to run for demos, but the database will not be reliably persistent across deployments or function lifecycles.

## Recommended Deployment Architecture

### Option 1: Recommended for Current Codebase

- Backend: Vercel
- Frontend: Streamlit Community Cloud
- Database: SQLite for demo only, or migrate to PostgreSQL for real persistence

### Option 2: Full Vercel Deployment

If you want the entire application on Vercel, you should:

1. Replace the Streamlit frontend with a Vercel-friendly frontend such as Next.js or React.
2. Replace SQLite with a cloud database such as Vercel Postgres, Neon, Supabase, or PlanetScale.

## Part A: Push Local Project to GitHub

If you want to push this local project to the created GitHub repository, run:

```powershell
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/vxk644-sw/AI_Resume_Skill_Matcher.git
git push -u origin main
```

If `origin` already exists, use:

```powershell
git remote set-url origin https://github.com/vxk644-sw/AI_Resume_Skill_Matcher.git
```

## Part B: Deploy FastAPI Backend on Vercel

## 1. Prepare the Repository

Make sure these files exist in the project root:

- `api/index.py`
- `vercel.json`
- `requirements.txt`

## 2. Import the GitHub Repository into Vercel

1. Sign in to Vercel.
2. Click `Add New Project`.
3. Import `AI_Resume_Skill_Matcher` from GitHub.
4. Select the repository.

## 3. Configure the Vercel Project

Use these settings:

- Framework Preset: `Other`
- Root Directory: project root
- Install Command: `pip install -r requirements.txt`
- Build Command: leave empty
- Output Directory: leave empty

## 4. Add Environment Variables

Add this variable in Vercel Project Settings:

- `RESUME_MATCHER_DATABASE_PATH=/tmp/resume_matcher.db`

Optional:

- `PYTHONUNBUFFERED=1`

## 5. Deploy

Click `Deploy`.

Once deployment finishes, test:

- `https://your-vercel-domain.vercel.app/health`
- `https://your-vercel-domain.vercel.app/docs`

## 6. Test the Analyze API

Use this sample request:

```json
{
  "resume_text": "Experienced Python developer with FastAPI, SQL, and Streamlit experience in analytics and dashboard development.",
  "job_description": "Looking for a Python developer with FastAPI, SQL, Docker, Azure, and communication skills."
}
```

Expected behavior:

- The API returns match score, matched skills, missing skills, suggestions, and timestamp.

## Part C: Deploy the Streamlit Frontend Separately

Because Streamlit is not suited to Vercel hosting, deploy it using Streamlit Community Cloud.

## 1. Open Streamlit Community Cloud

1. Sign in with GitHub.
2. Choose `New app`.
3. Select the repository `AI_Resume_Skill_Matcher`.
4. Set the main file path to:

```text
frontend/app.py
```

## 2. Set the Frontend Environment Variable

Set:

```text
RESUME_MATCHER_API_URL=https://your-vercel-domain.vercel.app/analyze
```

## 3. Deploy the Frontend

After deployment, open the Streamlit app and test a full end-to-end run.

## End-to-End Verification Checklist

After deployment, verify the following:

1. `GET /health` returns `200 OK`
2. `GET /docs` opens FastAPI docs
3. Streamlit app loads without error
4. Resume and job description can be submitted
5. Match score is displayed
6. Matched skills are displayed
7. Missing skills are highlighted in red
8. Suggestions are shown
9. API responses work from the deployed frontend

## Known Limitations on Vercel

1. SQLite stored in `/tmp` is temporary and not production-safe.
2. Streamlit cannot be fully hosted on Vercel in the current architecture.
3. Cold starts may affect response time on the backend.

## Recommended Next Upgrade for Production

To make the project production-ready:

1. Replace SQLite with PostgreSQL
2. Replace Streamlit with Next.js or React
3. Add authentication
4. Add resume file upload support
5. Add monitoring and logging

## Summary

You can deploy the **FastAPI backend** of this project on Vercel now.

You should **not present the current Streamlit plus SQLite stack as a full Vercel-native deployment**. For the current codebase, the correct setup is:

- Vercel for backend API
- Streamlit Cloud for frontend
- SQLite for demo use only

If you want a true full Vercel deployment, the frontend and database layers need to change.