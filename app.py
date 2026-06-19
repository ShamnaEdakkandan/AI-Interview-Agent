import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from resume_parser import extract_text_from_pdf
from agent import analyze_resume, generate_questions, evaluate_answer

st.set_page_config(page_title="AI Interview Agent", layout="wide")

st.title("🧠 AI Resume + Interview Agent")

# Upload Resume
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("📄 Resume Extracted Successfully")

    if st.button("Analyze Resume"):
        analysis = analyze_resume(resume_text)
        st.session_state["analysis"] = analysis
        st.write(analysis)

    if st.button("Generate Interview Questions"):
        questions = generate_questions(resume_text)
        st.session_state["questions"] = questions
        st.write(questions)

# Mock Interview Section
if "questions" in st.session_state:
    st.subheader("🎤 Mock Interview")

    questions = st.session_state["questions"].split("\n")

    for i, q in enumerate(questions):
        if q.strip() == "":
            continue

        st.write(f"**Q{i+1}: {q}**")

        answer = st.text_area(f"Your Answer {i+1}", key=f"ans_{i}")

        if st.button(f"Evaluate Answer {i+1}"):
            result = evaluate_answer(q, answer)
            st.write(result)