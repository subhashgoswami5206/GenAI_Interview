from pathlib import Path
import re

import streamlit as st

from interview.evaluate import evaluate_interview
from interview.generate_questions import generate_questions
from rag.ingest import ingest_document

BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"
VECTOR_DB_DIR = BASE_DIR / "vector_db"

DOCUMENTS_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="NexusAI",
    layout="wide",
)


@st.cache_resource
def get_ingest_function():
    return ingest_document


def has_vector_store() -> bool:
    return (VECTOR_DB_DIR / "chroma.sqlite3").exists()


def reset_interview():
    st.session_state.interview_started = False
    st.session_state.interview_completed = False
    st.session_state.questions = []
    st.session_state.answers = []
    st.session_state.current_question = 0
    st.session_state.final_feedback = ""


def parse_questions(raw_questions: str) -> list[str]:
    questions = []

    for line in raw_questions.splitlines():
        question = re.sub(r"^\s*\d+[\.\)]\s*", "", line).strip()
        if not question:
            continue

        questions.append(question)

    return questions


if "interview_started" not in st.session_state:
    reset_interview()

st.title("NexusAI")
st.markdown("### AI Interviewer using RAG")

with st.sidebar:
    st.header("Upload Documents")

    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx", "txt", "csv"],
    )

    job_description = st.file_uploader(
        "Upload Job Description",
        type=["pdf", "docx", "txt", "csv"],
    )

    resume_path = None
    jd_path = None

    if resume is not None:
        resume_path = DOCUMENTS_DIR / resume.name
        with open(resume_path, "wb") as file:
            file.write(resume.getbuffer())
        st.success(f"Saved: {resume.name}")

    if job_description is not None:
        jd_path = DOCUMENTS_DIR / job_description.name
        with open(jd_path, "wb") as file:
            file.write(job_description.getbuffer())
        st.success(f"Saved: {job_description.name}")

    if resume is not None and job_description is not None:
        if st.button("Process Documents", type="primary"):
            try:
                with st.spinner("Indexing documents..."):
                    ingest = get_ingest_function()
                    total_chunks = ingest(str(resume_path)) + ingest(str(jd_path))

                st.success(
                    f"Successfully indexed both documents. Created {total_chunks} chunks."
                )
            except Exception as exc:
                st.error(f"Error: {exc}")

    if has_vector_store():
        st.success("Knowledge Base Ready")
    else:
        st.warning("No Knowledge Base Yet")

st.divider()
st.subheader("Interview")

if st.session_state.interview_completed:
    st.success("Interview completed")
    st.markdown(st.session_state.final_feedback)

    if st.button("Start Interview Again", type="primary"):
        reset_interview()
        st.rerun()

elif not st.session_state.interview_started:
    st.write("Start the interview when your resume and job description are processed.")

    if st.button("Start Interview", type="primary", disabled=not has_vector_store()):
        try:
            with st.spinner("Generating interview questions..."):
                raw_questions = generate_questions()
                questions = parse_questions(raw_questions)

            if not questions:
                st.error("No interview questions were generated. Please try again.")
            else:
                st.session_state.questions = questions
                st.session_state.answers = []
                st.session_state.current_question = 0
                st.session_state.interview_started = True
                st.session_state.interview_completed = False
                st.session_state.final_feedback = ""
                st.rerun()
        except Exception as exc:
            st.error(f"Error: {exc}")

else:
    total_questions = len(st.session_state.questions)
    current_index = st.session_state.current_question
    current_question = st.session_state.questions[current_index]

    st.progress(current_index / total_questions)
    st.caption(f"Question {current_index + 1} of {total_questions}")
    st.markdown(f"**{current_question}**")

    with st.form(key=f"answer_form_{current_index}", clear_on_submit=True):
        answer = st.text_area("Your answer", height=180)
        submitted = st.form_submit_button("Submit Answer", type="primary")

    if submitted:
        if not answer.strip():
            st.warning("Please enter your answer before submitting.")
        else:
            st.session_state.answers.append(answer.strip())
            st.session_state.current_question += 1

            if st.session_state.current_question >= total_questions:
                try:
                    with st.spinner("Evaluating your full interview..."):
                        st.session_state.final_feedback = evaluate_interview(
                            st.session_state.questions,
                            st.session_state.answers,
                        )

                    st.session_state.interview_completed = True
                    st.session_state.interview_started = False
                except Exception as exc:
                    st.error(f"Error: {exc}")
                    st.session_state.current_question -= 1
                    st.session_state.answers.pop()

            st.rerun()

    if st.button("Restart Interview"):
        reset_interview()
        st.rerun()

st.divider()
st.caption("NexusAI - Powered by Gemini, ChromaDB, and RAG")
