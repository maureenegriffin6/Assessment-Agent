import streamlit as st
from ingest import read_file
from agent import start_question, resume

st.title("Questionnaire Assistant")

# --- password gate ---
if not st.session_state.get("authed"):
    pw = st.text_input("Password", type="password")
    if pw and pw == st.secrets["APP_PASSWORD"]:
        st.session_state["authed"] = True
        st.rerun()
    st.stop()
# --- end password gate ---

ss = st.session_state
for key, default in [("answers", {}), ("paused", None), ("queue", []),
                     ("prefs", []), ("doc", "")]:
    ss.setdefault(key, default)

def handle(q, out):
    if out["state"] == "done":
        ss.answers[q] = out["result"]
    else:
        out["question"] = q
        ss.paused = out

def process():
    while ss.queue and not ss.paused:
        q = ss.queue.pop(0)
        handle(q, start_question(q, ss.doc, ss.prefs))

file = st.file_uploader("Upload a document", type=["pdf", "docx", "xlsx", "txt"])
questions = st.text_area("Questions (one per line)")

if st.button("Start") and file and questions.strip():
    ss.doc = read_file(file)
    ss.queue = [q.strip() for q in questions.splitlines() if q.strip()]
    ss.answers, ss.paused, ss.prefs = {}, None, []
    with st.spinner("Working..."):
        process()

if ss.paused:
    p = ss.paused
    st.warning(f"**{p['question']}**\n\n{p['options']['reason']}")
    labels = [f"{o['label']}  —  {o.get('evidence', '')}" for o in p["options"]["options"]]
    choice = st.radio("Pick one:", labels + ["Other / none of these"])
    if