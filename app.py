# MEMBER 3: Web interface (Streamlit)
# Concepts: functions, st.session_state (memory between clicks), conditions.
# Run with:  streamlit run app.py

import time
import streamlit as st
from questions import QUESTIONS
from logic import get_questions, check_answer, get_grade
from leaderboard import save_score, load_scores

st.set_page_config(page_title="Python Quiz", page_icon="🐍")


def init_state():
    """Streamlit reruns the file on every click, so we store data in session_state."""
    defaults = {"page": "start", "name": "", "topic": None, "questions": [],
                "index": 0, "score": 0, "answered": False, "was_correct": False,
                "start_time": 0.0, "seconds": 0, "saved": False}
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def start_quiz(name, topic):
    st.session_state.update(name=name, topic=topic,
                            questions=get_questions(topic),
                            index=0, score=0, answered=False,
                            start_time=time.time(), saved=False, page="quiz")


def show_leaderboard():
    st.subheader("🏆 Leaderboard")
    scores = load_scores()
    if scores:
        table = [{"Name": r["name"], "Topic": r["topic"],
                  "Score": f'{r["score"]}/{r["total"]}', "Time (s)": r["seconds"]}
                 for r in scores]
        st.table(table)
    else:
        st.write("No scores yet. Be the first!")


def start_page():
    st.title("🐍 Python Quiz")
    name = st.text_input("Your name")
    topic = st.selectbox("Choose a topic", list(QUESTIONS.keys()))
    if st.button("Start quiz"):
        if name.strip() == "":
            st.warning("Please enter your name.")
        else:
            start_quiz(name.strip(), topic)
            st.rerun()
    show_leaderboard()


def quiz_page():
    s = st.session_state
    q = s.questions[s.index]
    total = len(s.questions)

    st.progress(s.index / total)
    st.subheader(f"Question {s.index + 1} of {total}")
