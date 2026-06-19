from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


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
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def generate_questions(resume_text):
    prompt = f"""
Based on this resume, generate 5 technical + 3 behavioral interview questions:

{resume_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def evaluate_answer(question, answer):
    prompt = f"""
You are an interviewer.

Question: {question}

Candidate Answer: {answer}

Evaluate:
- Score (0-10)
- Feedback
- Better answer suggestion
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content