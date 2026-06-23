import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from resume_parser import extract_text_from_pdf
from agent import analyze_resume, generate_questions, evaluate_answer

# -----------------------------------
# Page Config
# -----------------------------------
st.set_page_config(
    page_title="AI Interview Agent",
    page_icon="🧠",
    layout="wide"
)

# -----------------------------------
# Custom CSS
# -----------------------------------
st.markdown("""
<style>

.main {
    background-color: #F4F8FF;
}

.stApp {
    background: #F4F8FF;
}

/* Header */
.hero {
    background: linear-gradient(135deg, #0B3D91, #2563EB);
    padding: 2rem;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    margin-bottom: 10px;
}

.hero p {
    font-size: 18px;
}

/* Cards */
.card {
    background: white;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.metric-card {
    background: linear-gradient(135deg,#0B3D91,#2563EB);
    color: white;
    padding: 20px;
    border-radius: 18px;
    text-align:center;
}

.metric-card h2 {
    color:white;
    margin:0;
}

.stButton button {
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    padding:10px 25px;
    font-weight:600;
    width:100%;
}

.stButton button:hover {
    background:#1D4ED8;
    color:white;
}

.question-card{
    background:white;
    padding:15px;
    border-radius:15px;
    border-left:5px solid #2563EB;
    margin-bottom:10px;
}

.result-box{
    background:#EEF4FF;
    padding:15px;
    border-radius:15px;
    border:1px solid #D7E3FF;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# Sidebar
# -----------------------------------
with st.sidebar:
    st.title("🧠 AI Agent")

    st.markdown("---")

    st.markdown("""
    ### Features

     Resume Analysis

     Interview Questions

     Mock Interview

     AI Feedback
    """)

    st.markdown("---")

    st.info(
        "Upload your resume and let AI evaluate your skills, generate interview questions, and conduct a mock interview."
    )

# -----------------------------------
# Hero Section
# -----------------------------------
st.markdown("""
<div class="hero">
    <h1>🚀PrepAI</h1>
    <p>
        Analyze resumes, generate personalized interview questions,
        and get AI-powered feedback on your answers.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------------------
# Dashboard Metrics
# -----------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <h2>Resume AI</h2>
        Analyze Skills & Strengths
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <h2>Interview Prep</h2>
        Personalized Questions
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <h2>AI Evaluation</h2>
        Instant Feedback
    </div>
    """, unsafe_allow_html=True)

st.write("")

# -----------------------------------
# Resume Upload Section
# -----------------------------------
st.markdown("""
<div class="card">
<h3>📄 Upload Resume</h3>
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Choose your Resume (PDF)",
    type=["pdf"]
)

# -----------------------------------
# Process Resume
# -----------------------------------
if uploaded_file:

    resume_text = extract_text_from_pdf(uploaded_file)

    st.success(" Resume Extracted Successfully")

    tab1, tab2, tab3 = st.tabs([
        "📊 Resume Analysis",
        "🎯 Generate Questions",
        "🎤 Mock Interview"
    ])

    # -----------------------------
    # Resume Analysis
    # -----------------------------
    with tab1:

        if st.button("Analyze Resume"):

            with st.spinner("Analyzing Resume..."):

                analysis = analyze_resume(resume_text)

                st.session_state["analysis"] = analysis

            st.markdown("""
            <div class="result-box">
            </div>
            """, unsafe_allow_html=True)

            st.write(analysis)

    # -----------------------------
    # Generate Questions
    # -----------------------------
    with tab2:

        if st.button("Generate Interview Questions"):

            with st.spinner("Generating Questions..."):

                questions = generate_questions(resume_text)

                st.session_state["questions"] = questions

            st.success("Questions Generated Successfully")

            st.write(questions)

    # -----------------------------
    # Mock Interview
    # -----------------------------
    with tab3:

        if "questions" not in st.session_state:
            st.warning(
                "Generate interview questions first."
            )

        else:

            st.subheader("🎤 Mock Interview")

            questions = st.session_state["questions"].split("\n")

            for i, q in enumerate(questions):

                if not q.strip():
                    continue

                st.markdown(
                    f"""
                    <div class="question-card">
                    <b>Q{i+1}:</b> {q}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                answer = st.text_area(
                    "Your Answer",
                    key=f"ans_{i}",
                    height=120
                )

                if st.button(
                    f"Evaluate Answer {i+1}",
                    key=f"btn_{i}"
                ):

                    with st.spinner("Evaluating Answer..."):

                        result = evaluate_answer(
                            q,
                            answer
                        )

                    st.markdown("""
                    <div class="result-box">
                    </div>
                    """, unsafe_allow_html=True)

                    st.write(result)

# -----------------------------------
# Footer
# -----------------------------------
st.markdown("---")

st.caption(
    "© 2026 AI Resume + Interview Agent | Powered by OpenAI"
)