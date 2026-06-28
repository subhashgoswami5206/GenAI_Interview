import streamlit as st

def initialize_interview(questions):
    if "questions" not in st.session_state:
        # Convert multiline string into a list of questions
        st.session_state.questions = [
            q.strip() for q in questions.split("\n") if q.strip()
        ]

        if "current_question" not in st.session_state:
            st.session_state.current_question = 0

            if "answers" not in st.session_state:
                st.session_state.answers = []


def get_current_question():
    if st.session_state.current_question < len(st.session_state.questions):
        return st.session_state.questions[st.session_state.current_question]
    return None


def next_question(answer):
    st.session_state.answers.append(answer)
    st.session_state.current_question += 1