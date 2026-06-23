from __future__ import annotations

import os

import requests
import streamlit as st


API_URL = os.getenv("RESUME_MATCHER_API_URL", "http://127.0.0.1:8000/analyze")


st.set_page_config(page_title="AI Resume Skill Matcher", page_icon="📄", layout="wide")

st.markdown(
    """
    <style>
        .app-shell {
            background: linear-gradient(180deg, #f7f9fc 0%, #eef3f8 100%);
            padding: 1.2rem;
            border-radius: 18px;
            border: 1px solid #d8e2ee;
        }
        .result-card {
            background: #ffffff;
            padding: 1rem 1.2rem;
            border-radius: 16px;
            border: 1px solid #d9e4ef;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
            margin-bottom: 1rem;
        }
        .missing-chip {
            display: inline-block;
            margin: 0.2rem 0.35rem 0.2rem 0;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            background: #fde8e8;
            color: #b42318;
            font-weight: 600;
        }
        .matched-chip {
            display: inline-block;
            margin: 0.2rem 0.35rem 0.2rem 0;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            background: #e7f6ec;
            color: #1f7a43;
            font-weight: 600;
        }
        .small-note {
            color: #526071;
            font-size: 0.92rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("AI-Based Resume Skill Matcher")
st.caption("Compare a resume against a job description and get a score, skill gaps, and improvement guidance.")

st.markdown('<div class="app-shell">', unsafe_allow_html=True)

left_col, right_col = st.columns(2)

with left_col:
    resume_text = st.text_area(
        "Resume Input",
        height=320,
        placeholder="Paste the candidate's resume here...",
    )

with right_col:
    job_description = st.text_area(
        "Job Description",
        height=320,
        placeholder="Paste the target job description here...",
    )

analyze_clicked = st.button("Analyze Match", type="primary", use_container_width=True)


def render_skill_chips(skills: list[str], chip_class: str, empty_message: str) -> None:
    if not skills:
        st.write(empty_message)
        return

    chips = "".join(f'<span class="{chip_class}">{skill}</span>' for skill in skills)
    st.markdown(chips, unsafe_allow_html=True)


if analyze_clicked:
    if not resume_text.strip() or not job_description.strip():
        st.error("Both the resume and job description are required.")
    else:
        with st.spinner("Analyzing match..."):
            try:
                response = requests.post(
                    API_URL,
                    json={
                        "resume_text": resume_text,
                        "job_description": job_description,
                    },
                    timeout=60,
                )
                response.raise_for_status()
                data = response.json()
            except requests.RequestException as exc:
                st.error(
                    "The API request failed. Start the FastAPI server and verify the RESUME_MATCHER_API_URL setting."
                )
                st.caption(str(exc))
            else:
                score = int(data["match_score"])

                metric_col, semantic_col = st.columns([2, 1])
                with metric_col:
                    st.metric("Match Score", f"{score}%")
                    st.progress(score / 100)
                with semantic_col:
                    st.metric("Semantic Similarity", f"{float(data['semantic_similarity']) * 100:.1f}%")

                st.markdown('<div class="result-card">', unsafe_allow_html=True)
                st.subheader("Matched Skills")
                render_skill_chips(data["matched_skills"], "matched-chip", "No matched skills were detected.")
                st.markdown('</div>', unsafe_allow_html=True)

                st.markdown('<div class="result-card">', unsafe_allow_html=True)
                st.subheader("Missing Skills")
                render_skill_chips(data["missing_skills"], "missing-chip", "No obvious skill gaps were detected.")
                st.markdown('</div>', unsafe_allow_html=True)

                st.markdown('<div class="result-card">', unsafe_allow_html=True)
                st.subheader("Suggestions")
                for suggestion in data["suggestions"]:
                    st.write(f"- {suggestion}")
                st.markdown(
                    f'<p class="small-note">Analysis saved at {data["created_at"]}.</p>',
                    unsafe_allow_html=True,
                )
                st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
