from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "llama-3.3-70b-versatile"


def analyze_resume(resume_text):
    prompt = f"""
You are an expert recruiter.

Analyze this resume:

{resume_text}

Return:
1. Skills summary
2. Weak areas
3. Job roles suitable for this candidate
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def generate_questions(resume_text):
    prompt = f"""
Based on this resume, generate:

- 5 Technical Interview Questions
- 3 Behavioral Interview Questions

Resume:
{resume_text}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def evaluate_answer(question, answer):
    prompt = f"""
You are an interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate:

1. Score (0-10)
2. Strengths
3. Weaknesses
4. Better Answer Suggestion
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content